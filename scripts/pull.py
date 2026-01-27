#!/usr/bin/env python3
"""
Pull Smartsheet closeout data into SQLite database.

Usage:
    python scripts/pull.py                           # Pull XCS Run 24 (default)
    python scripts/pull.py --instrument MFX --run 23 # Pull specific instrument/run
    python scripts/pull.py --sheet-id 123456789      # Pull specific sheet
    python scripts/pull.py --full-refresh            # Force re-pull all
"""

import argparse
import os
import re
import sqlite3
from datetime import datetime
from pathlib import Path

import requests
import smartsheet
from dotenv import load_dotenv


def safe_str(val):
    """Convert a value to string, handling Smartsheet SDK types like EnumeratedValue."""
    if val is None:
        return None
    # EnumeratedValue and similar SDK types have a .value attribute
    if hasattr(val, "value"):
        return safe_str(val.value)
    return str(val)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Pull Smartsheet closeout data into SQLite database.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/pull.py                            # Pull XCS Run 24 (default)
  python scripts/pull.py --instrument MFX --run 23  # Pull specific instrument/run
  python scripts/pull.py --sheet-id 123456789       # Pull specific sheet by ID
  python scripts/pull.py --full-refresh             # Force re-pull all sheets
        """,
    )
    parser.add_argument(
        "--instrument",
        default="XCS",
        help="Instrument to filter sheets (default: XCS)",
    )
    parser.add_argument(
        "--run",
        default="24",
        help="Run number to filter sheets (default: 24)",
    )
    parser.add_argument(
        "--sheet-id",
        type=int,
        action="append",
        dest="sheet_ids",
        help="Specific sheet ID(s) to pull (can be repeated)",
    )
    parser.add_argument(
        "--full-refresh",
        action="store_true",
        help="Force re-pull even if version unchanged",
    )
    parser.add_argument(
        "--db-path",
        type=Path,
        default=None,
        help="Path to SQLite database (default: $SMARTSHEET_DATA_DIR/closeout_notes.db)",
    )
    args = parser.parse_args()
    if args.db_path is None:
        args.db_path = get_data_dir() / "closeout_notes.db"
    return args


def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).parent.parent


def get_data_dir() -> Path:
    """Get the data directory from SMARTSHEET_DATA_DIR env var or project default."""
    env_dir = os.getenv("SMARTSHEET_DATA_DIR")
    if env_dir:
        return Path(env_dir)
    return get_project_root() / "data"


def init_database(db_path: Path) -> sqlite3.Connection:
    """Initialize SQLite database from schema.sql."""
    db_path.parent.mkdir(parents=True, exist_ok=True)

    # Convert Path to string for Python 3.6 compatibility
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row

    schema_path = get_project_root() / "schema.sql"
    if schema_path.exists():
        with open(schema_path) as f:
            schema_sql = f.read()
        conn.executescript(schema_sql)
        conn.commit()
    else:
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    return conn


def get_smartsheet_client() -> smartsheet.Smartsheet:
    """Initialize Smartsheet client with API key from environment or .env file."""
    env_path = get_project_root() / ".env"
    load_dotenv(env_path)

    api_key = os.getenv("SMARTSHEET_API_KEY")
    if not api_key:
        raise ValueError("SMARTSHEET_API_KEY not set (check env.sh or .env file)")

    client = smartsheet.Smartsheet(api_key)
    client.errors_as_exceptions(True)
    return client


def find_closeout_sheets(
    client: smartsheet.Smartsheet, instrument: str, run: str
) -> list:
    """Find closeout sheets matching instrument and run."""
    response = client.Sheets.list_sheets(include_all=True)
    sheets = response.data

    closeout_sheets = []
    for sheet in sheets:
        name_lower = sheet.name.lower()
        # Match sheets with "closeout" or "close out" in name
        if "closeout" in name_lower or "close out" in name_lower:
            closeout_sheets.append(sheet)

    return closeout_sheets


def extract_experiment_info(sheet_name: str) -> tuple:
    """
    Extract experiment ID and spokesperson from sheet name.

    Expected format: "Experiment Closeout {experiment_id} {spokesperson}"
    Example: "Experiment Closeout 1008275 Powers-Riggs"

    Returns:
        tuple: (experiment_id, spokesperson) or (None, None) if not matched
    """
    # Try pattern: Closeout followed by number and name
    pattern = r"[Cc]lose\s*[Oo]ut\s+(\d+)\s+(.+)"
    match = re.search(pattern, sheet_name)
    if match:
        return match.group(1), match.group(2).strip()
    return None, None


def should_sync_sheet(
    conn: sqlite3.Connection, sheet_id: int, api_version: int, full_refresh: bool
) -> bool:
    """Check if sheet should be synced based on version."""
    if full_refresh:
        return True

    cursor = conn.execute(
        "SELECT version FROM sheets WHERE sheet_id = ?", (sheet_id,)
    )
    row = cursor.fetchone()

    if row is None:
        return True  # New sheet, needs sync

    stored_version = row["version"]
    if stored_version is None:
        return True  # No version stored, needs sync

    return api_version > stored_version  # Sync if version increased


def sync_sheet(
    conn: sqlite3.Connection,
    client: smartsheet.Smartsheet,
    sheet_summary,
    instrument: str,
    run: str,
    attachments_dir: Path,
) -> bool:
    """
    Sync a single sheet's data to the database.

    Returns:
        bool: True if synced, False if skipped
    """
    sheet_id = sheet_summary.id
    sheet_name = sheet_summary.name

    # Fetch full sheet data with attachments
    sheet = client.Sheets.get_sheet(
        sheet_id,
        include="attachments,rowAttachments",
    )

    # Extract experiment info from sheet name
    experiment_id, spokesperson = extract_experiment_info(sheet_name)

    # Get user info for created_by/modified_by
    def get_user_display(user_obj):
        if user_obj is None:
            return None
        if hasattr(user_obj, "name") and user_obj.name:
            return user_obj.name
        if hasattr(user_obj, "email") and user_obj.email:
            return user_obj.email
        return None

    # Upsert sheet record
    conn.execute(
        """
        INSERT OR REPLACE INTO sheets
        (sheet_id, sheet_name, experiment_id, spokesperson, instrument, run,
         permalink, owner, row_count, version, smartsheet_modified_at, fetched_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            sheet.id,
            sheet.name,
            experiment_id,
            spokesperson,
            instrument,
            run,
            sheet.permalink,
            sheet.owner if hasattr(sheet, "owner") else None,
            len(sheet.rows) if sheet.rows else 0,
            sheet.version if hasattr(sheet, "version") else None,
            sheet.modified_at.isoformat() if hasattr(sheet, "modified_at") and sheet.modified_at else None,
            datetime.now().isoformat(),
        ),
    )

    # Sync columns
    if sheet.columns:
        for col in sheet.columns:
            conn.execute(
                """
                INSERT OR REPLACE INTO columns
                (column_id, sheet_id, title, column_type, column_index, is_primary)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    col.id,
                    sheet.id,
                    col.title,
                    safe_str(col.type) if hasattr(col, "type") else None,
                    col.index if hasattr(col, "index") else None,
                    1 if (hasattr(col, "primary") and col.primary) else 0,
                ),
            )

    # Build column lookup for cell insertion
    column_titles = {col.id: col.title for col in sheet.columns} if sheet.columns else {}

    # Sync rows and cells
    if sheet.rows:
        for row in sheet.rows:
            # Get user info
            created_by = get_user_display(row.created_by) if hasattr(row, "created_by") else None
            modified_by = get_user_display(row.modified_by) if hasattr(row, "modified_by") else None

            conn.execute(
                """
                INSERT OR REPLACE INTO rows
                (row_id, sheet_id, row_number, parent_row_id, created_at, created_by, modified_at, modified_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    row.id,
                    sheet.id,
                    row.row_number if hasattr(row, "row_number") else None,
                    row.parent_id if hasattr(row, "parent_id") else None,
                    row.created_at.isoformat() if hasattr(row, "created_at") and row.created_at else None,
                    created_by,
                    row.modified_at.isoformat() if hasattr(row, "modified_at") and row.modified_at else None,
                    modified_by,
                ),
            )

            # Sync cells
            if row.cells:
                for cell in row.cells:
                    col_title = column_titles.get(cell.column_id, "Unknown")
                    conn.execute(
                        """
                        INSERT OR REPLACE INTO cells
                        (sheet_id, row_id, column_id, column_title, value, display_value)
                        VALUES (?, ?, ?, ?, ?, ?)
                        """,
                        (
                            sheet.id,
                            row.id,
                            cell.column_id,
                            col_title,
                            safe_str(cell.value),
                            safe_str(cell.display_value) if hasattr(cell, "display_value") else None,
                        ),
                    )

    # Sync attachments
    sync_attachments(conn, client, sheet, attachments_dir)

    conn.commit()
    return True


def sync_attachments(
    conn: sqlite3.Connection,
    client: smartsheet.Smartsheet,
    sheet,
    attachments_dir: Path,
):
    """Download and record attachments for a sheet."""
    sheet_attachments_dir = attachments_dir / str(sheet.id)

    # Collect all attachments (sheet-level and row-level)
    all_attachments = []

    # Sheet-level attachments
    if hasattr(sheet, "attachments") and sheet.attachments:
        for att in sheet.attachments:
            all_attachments.append((att, None))  # (attachment, row_id)

    # Row-level attachments
    if sheet.rows:
        for row in sheet.rows:
            if hasattr(row, "attachments") and row.attachments:
                for att in row.attachments:
                    all_attachments.append((att, row.id))

    if not all_attachments:
        return

    # Create directory for this sheet's attachments
    sheet_attachments_dir.mkdir(parents=True, exist_ok=True)

    for att, row_id in all_attachments:
        # Generate local filename
        safe_name = re.sub(r'[^\w\-_\.]', '_', att.name)
        local_filename = f"{att.id}_{safe_name}"
        local_path = sheet_attachments_dir / local_filename
        relative_path = f"data/attachments/{sheet.id}/{local_filename}"

        # Download if not already present
        fetched_at = None
        if not local_path.exists():
            try:
                # Get fresh attachment info with download URL
                att_detail = client.Attachments.get_attachment(sheet.id, att.id)
                if hasattr(att_detail, "url") and att_detail.url:
                    response = requests.get(att_detail.url, timeout=60)
                    response.raise_for_status()
                    local_path.write_bytes(response.content)
                    fetched_at = datetime.now().isoformat()
            except Exception as e:
                print(f"  Warning: Failed to download attachment {att.name}: {e}")
                fetched_at = None
        else:
            # File already exists
            fetched_at = datetime.now().isoformat()

        # Get user info
        created_by = None
        if hasattr(att, "created_by") and att.created_by:
            if hasattr(att.created_by, "name"):
                created_by = att.created_by.name
            elif hasattr(att.created_by, "email"):
                created_by = att.created_by.email

        # Record in database
        conn.execute(
            """
            INSERT OR REPLACE INTO attachments
            (attachment_id, sheet_id, row_id, name, mime_type, size_in_kb,
             local_path, smartsheet_url, created_at, created_by, fetched_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                att.id,
                sheet.id,
                row_id,
                att.name,
                att.mime_type if hasattr(att, "mime_type") else None,
                att.size_in_kb if hasattr(att, "size_in_kb") else None,
                relative_path,
                None,  # Don't store URL as it expires
                att.created_at.isoformat() if hasattr(att, "created_at") and att.created_at else None,
                created_by,
                fetched_at,
            ),
        )


def log_sync(
    conn: sqlite3.Connection,
    sync_type: str,
    instrument: str,
    run: str,
    sheets_synced: int,
    started_at: datetime,
    status: str,
    error_message: str = None,
):
    """Log sync operation to sync_log table."""
    conn.execute(
        """
        INSERT INTO sync_log
        (sync_type, instrument, run, sheets_synced, started_at, completed_at, status, error_message)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            sync_type,
            instrument,
            run,
            sheets_synced,
            started_at.isoformat(),
            datetime.now().isoformat(),
            status,
            error_message,
        ),
    )
    conn.commit()


def main():
    """Main entry point."""
    args = parse_args()

    print("Smartsheet Pull Script")
    print("=" * 60)

    # Initialize database
    print(f"\nInitializing database: {args.db_path}")
    conn = init_database(args.db_path)

    # Initialize Smartsheet client
    print("Connecting to Smartsheet API...")
    client = get_smartsheet_client()

    # Determine which sheets to sync
    attachments_dir = get_data_dir() / "attachments"
    started_at = datetime.now()
    sheets_synced = 0
    sheets_skipped = 0
    errors = []

    if args.sheet_ids:
        # Pull specific sheets by ID
        print(f"\nPulling {len(args.sheet_ids)} specific sheet(s)...")
        sync_type = "specific"

        for sheet_id in args.sheet_ids:
            try:
                # Get sheet summary first to check version
                sheet_summary = client.Sheets.get_sheet(sheet_id, page_size=1)

                if should_sync_sheet(conn, sheet_id, sheet_summary.version, args.full_refresh):
                    print(f"\n  Syncing sheet {sheet_id}: {sheet_summary.name}")
                    sync_sheet(conn, client, sheet_summary, args.instrument, args.run, attachments_dir)
                    sheets_synced += 1
                else:
                    print(f"\n  Skipping sheet {sheet_id} (version unchanged)")
                    sheets_skipped += 1

            except Exception as e:
                error_msg = f"Sheet {sheet_id}: {e}"
                print(f"\n  Error: {error_msg}")
                errors.append(error_msg)

    else:
        # Find and pull closeout sheets for instrument/run
        print(f"\nFinding closeout sheets for {args.instrument} Run {args.run}...")
        sync_type = "incremental" if not args.full_refresh else "full"

        closeout_sheets = find_closeout_sheets(client, args.instrument, args.run)
        print(f"Found {len(closeout_sheets)} closeout sheet(s)")

        for sheet_summary in closeout_sheets:
            try:
                sheet_version = sheet_summary.version if hasattr(sheet_summary, "version") else None

                if should_sync_sheet(conn, sheet_summary.id, sheet_version, args.full_refresh):
                    print(f"\n  Syncing: {sheet_summary.name}")
                    sync_sheet(conn, client, sheet_summary, args.instrument, args.run, attachments_dir)
                    sheets_synced += 1
                else:
                    print(f"\n  Skipping: {sheet_summary.name} (version unchanged)")
                    sheets_skipped += 1

            except Exception as e:
                error_msg = f"{sheet_summary.name}: {e}"
                print(f"\n  Error: {error_msg}")
                errors.append(error_msg)

    # Log sync results
    status = "success" if not errors else ("partial" if sheets_synced > 0 else "failed")
    error_message = "; ".join(errors) if errors else None
    log_sync(conn, sync_type, args.instrument, args.run, sheets_synced, started_at, status, error_message)

    # Summary
    print("\n" + "=" * 60)
    print("Sync Complete!")
    print(f"  Sheets synced:  {sheets_synced}")
    print(f"  Sheets skipped: {sheets_skipped}")
    if errors:
        print(f"  Errors:         {len(errors)}")
    print(f"  Database:       {args.db_path}")
    print("=" * 60)

    conn.close()


if __name__ == "__main__":
    main()
