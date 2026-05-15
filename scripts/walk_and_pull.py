#!/usr/bin/env python3
"""
Walk the Smartsheet folder tree and pull every closeout sheet.

Replaces the static SHEET_IDS list in pull_all.sh. Traverses:

    Workspace "LCLS Experiments"
      └─ Folder "Run N Experiments"   (run >= 20)
           └─ Folder "<Instrument>"   (e.g. XCS, CXI, chemRIXS)
                └─ Sheet "Experiment Closeout ..."

Invokes scripts/pull.py as a subprocess per sheet, passing --instrument
and --run so the sheets table gets labeled correctly (the original bug:
pull_all.sh never passed these, so SQL DEFAULTs labeled everything XCS/24).
"""

import argparse
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

import smartsheet
from dotenv import load_dotenv


WORKSPACE_NAME = "LCLS Experiments"
RUN_FOLDER_RE = re.compile(r"^Run\s+(\d+)\s+Experiments\s*$", re.IGNORECASE)
MIN_RUN = 20
CLOSEOUT_PREFIX = "experiment closeout"
RATE_LIMIT_SLEEP = 0.2  # 300 req/min


def get_project_root() -> Path:
    return Path(__file__).parent.parent


def get_smartsheet_client() -> smartsheet.Smartsheet:
    load_dotenv(get_project_root() / ".env")
    api_key = os.getenv("SMARTSHEET_API_KEY")
    if not api_key:
        raise SystemExit("SMARTSHEET_API_KEY not set (check env.sh or .env file)")
    client = smartsheet.Smartsheet(api_key)
    # Discovery calls handle errors manually because the SDK has a bug where
    # 429 retries crash with AttributeError on RateLimitExceededError lookup.
    client.errors_as_exceptions(False)
    return client


def _is_error(response) -> bool:
    return getattr(response, "result", None) is not None and getattr(response.result, "code", None) is not None


def _api(callable_, *args, max_attempts: int = 6, **kwargs):
    """Call a Smartsheet SDK method with exponential backoff on 429/5xx."""
    delay = 2.0
    for attempt in range(1, max_attempts + 1):
        resp = callable_(*args, **kwargs)
        if not _is_error(resp):
            return resp
        code = resp.result.status_code if hasattr(resp.result, "status_code") else None
        msg = getattr(resp.result, "message", "")
        if code in (429, 500, 502, 503, 504) and attempt < max_attempts:
            print(f"  API {code} (attempt {attempt}/{max_attempts}): {msg}; sleeping {delay:.1f}s")
            time.sleep(delay)
            delay = min(delay * 2, 60.0)
            continue
        raise SystemExit(f"Smartsheet API error {code}: {msg}")
    raise SystemExit("Smartsheet API: retries exhausted")


def find_workspace(client: smartsheet.Smartsheet, name: str):
    """Resolve workspace by name from Home contents (avoids hardcoded ID)."""
    home = _api(client.Home.list_all_contents)
    for ws in home.workspaces or []:
        if ws.name == name:
            return _api(client.Workspaces.get_workspace, ws.id)
    raise SystemExit(f"Workspace not found: {name!r}")


def is_closeout_sheet(sheet) -> bool:
    return sheet.name.strip().lower().startswith(CLOSEOUT_PREFIX)


def walk_run_folder(client, run_folder, run_number: int):
    """Yield (instrument, run, sheet) for each closeout sheet under a Run folder."""
    folder = _api(client.Folders.get_folder, run_folder.id)
    for subfolder in folder.folders or []:
        instrument = subfolder.name.strip()
        sub = _api(client.Folders.get_folder, subfolder.id)
        for sheet in sub.sheets or []:
            if is_closeout_sheet(sheet):
                yield instrument, str(run_number), sheet


def walk_workspace(client, workspace):
    """Yield (instrument, run, sheet) across all run folders in the workspace."""
    for folder in workspace.folders or []:
        m = RUN_FOLDER_RE.match(folder.name.strip())
        if not m:
            continue
        run_number = int(m.group(1))
        if run_number < MIN_RUN:
            continue
        print(f"\n[Run {run_number}] folder: {folder.name}")
        yield from walk_run_folder(client, folder, run_number)


def run_pull(sheet_id: int, instrument: str, run: str, db_path: Path,
             full_refresh: bool) -> bool:
    """Invoke scripts/pull.py as a subprocess (matches old pull_all.sh shape)."""
    cmd = [
        "uv", "run", "--frozen", "scripts/pull.py",
        "--sheet-id", str(sheet_id),
        "--instrument", instrument,
        "--run", run,
        "--db-path", str(db_path),
    ]
    if full_refresh:
        cmd.append("--full-refresh")
    result = subprocess.run(cmd, cwd=str(get_project_root()))
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--db-path", type=Path, required=True,
                        help="Path to SQLite database")
    parser.add_argument("--full-refresh", action="store_true",
                        help="Force re-pull even if version unchanged")
    args = parser.parse_args()

    client = get_smartsheet_client()
    workspace = find_workspace(client, WORKSPACE_NAME)
    print(f"Workspace: {workspace.name} (id={workspace.id})")

    targets = list(walk_workspace(client, workspace))
    total = len(targets)
    print(f"\nDiscovered {total} closeout sheets to process\n")

    success = 0
    failed = 0
    counts = defaultdict(int)
    for i, (instrument, run, sheet) in enumerate(targets, 1):
        print(f"[{i}/{total}] {instrument} Run {run}: {sheet.name} (id={sheet.id})")
        if run_pull(sheet.id, instrument, run, args.db_path, args.full_refresh):
            success += 1
            counts[(instrument, run)] += 1
        else:
            failed += 1
            print(f"  WARNING: pull.py failed for sheet {sheet.id}")
        time.sleep(RATE_LIMIT_SLEEP)

    print("\n" + "=" * 60)
    print("COMPLETE")
    print("=" * 60)
    print(f"  Total:   {total}")
    print(f"  Success: {success}")
    print(f"  Failed:  {failed}")
    print(f"\nDatabase: {args.db_path}\n")
    print("Per instrument x run:")
    for (instrument, run), n in sorted(counts.items(), key=lambda x: (-int(x[0][1]), x[0][0])):
        print(f"  {instrument:<12} Run {run:>3}: {n}")

    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
