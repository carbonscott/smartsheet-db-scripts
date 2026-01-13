#!/usr/bin/env python3
"""Tests for scripts/pull.py"""

import sqlite3
import tempfile
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.pull import (
    extract_experiment_info,
    init_database,
    log_sync,
    should_sync_sheet,
    sync_sheet,
)


# =============================================================================
# Fixtures
# =============================================================================


@pytest.fixture
def temp_db():
    """Create a temporary database for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "test.db"
        conn = init_database(db_path)
        yield conn
        conn.close()


@pytest.fixture
def temp_db_path():
    """Return a temporary database path."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir) / "test.db"


# =============================================================================
# Unit Tests: extract_experiment_info
# =============================================================================


class TestExtractExperimentInfo:
    """Tests for sheet name parsing."""

    def test_standard_format(self):
        """Test standard 'Experiment Closeout {id} {name}' format."""
        result = extract_experiment_info("Experiment Closeout 1008275 Powers-Riggs")
        assert result == ("1008275", "Powers-Riggs")

    def test_closeout_only(self):
        """Test 'Closeout {id} {name}' format without 'Experiment'."""
        result = extract_experiment_info("Closeout 1008365 Chen")
        assert result == ("1008365", "Chen")

    def test_close_out_with_space(self):
        """Test 'Close Out' with space between words."""
        result = extract_experiment_info("Close Out 1008367 Castellano")
        assert result == ("1008367", "Castellano")

    def test_multi_word_spokesperson(self):
        """Test spokesperson name with multiple words."""
        result = extract_experiment_info("Experiment Closeout 1008469 Van Der Berg")
        assert result == ("1008469", "Van Der Berg")

    def test_lowercase_closeout(self):
        """Test lowercase 'closeout'."""
        result = extract_experiment_info("experiment closeout 1008534 Dauskardt")
        assert result == ("1008534", "Dauskardt")

    def test_no_match_random_name(self):
        """Test that random sheet names return (None, None)."""
        result = extract_experiment_info("Random Sheet Name")
        assert result == (None, None)

    def test_no_match_no_number(self):
        """Test sheet name with closeout but no experiment ID."""
        result = extract_experiment_info("Experiment Closeout Summary")
        assert result == (None, None)

    def test_trailing_whitespace(self):
        """Test that trailing whitespace is stripped from spokesperson."""
        result = extract_experiment_info("Closeout 1008595 Lindenberg   ")
        assert result == ("1008595", "Lindenberg")


# =============================================================================
# Unit Tests: should_sync_sheet
# =============================================================================


class TestShouldSyncSheet:
    """Tests for version-based sync decision logic."""

    def test_new_sheet_should_sync(self, temp_db):
        """New sheet not in database should sync."""
        result = should_sync_sheet(temp_db, 123456, 1, full_refresh=False)
        assert result is True

    def test_version_unchanged_should_skip(self, temp_db):
        """Same version should skip sync."""
        # Insert sheet with version=5
        temp_db.execute(
            "INSERT INTO sheets (sheet_id, sheet_name, version) VALUES (?, ?, ?)",
            (123456, "Test Sheet", 5),
        )
        temp_db.commit()

        # Check with same version
        result = should_sync_sheet(temp_db, 123456, 5, full_refresh=False)
        assert result is False

    def test_version_increased_should_sync(self, temp_db):
        """Higher version should trigger sync."""
        # Insert sheet with version=5
        temp_db.execute(
            "INSERT INTO sheets (sheet_id, sheet_name, version) VALUES (?, ?, ?)",
            (123456, "Test Sheet", 5),
        )
        temp_db.commit()

        # Check with higher version
        result = should_sync_sheet(temp_db, 123456, 6, full_refresh=False)
        assert result is True

    def test_full_refresh_always_syncs(self, temp_db):
        """Full refresh should sync regardless of version."""
        # Insert sheet with version=5
        temp_db.execute(
            "INSERT INTO sheets (sheet_id, sheet_name, version) VALUES (?, ?, ?)",
            (123456, "Test Sheet", 5),
        )
        temp_db.commit()

        # Full refresh with same version should still sync
        result = should_sync_sheet(temp_db, 123456, 5, full_refresh=True)
        assert result is True

    def test_null_version_should_sync(self, temp_db):
        """Sheet with NULL version should sync."""
        # Insert sheet with NULL version
        temp_db.execute(
            "INSERT INTO sheets (sheet_id, sheet_name, version) VALUES (?, ?, ?)",
            (123456, "Test Sheet", None),
        )
        temp_db.commit()

        result = should_sync_sheet(temp_db, 123456, 1, full_refresh=False)
        assert result is True


# =============================================================================
# Unit Tests: init_database
# =============================================================================


class TestInitDatabase:
    """Tests for database initialization."""

    def test_creates_all_tables(self, temp_db_path):
        """Verify all required tables are created."""
        conn = init_database(temp_db_path)

        cursor = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )
        table_names = {row[0] for row in cursor.fetchall()}

        expected_tables = {"sheets", "columns", "rows", "cells", "attachments", "sync_log"}
        assert expected_tables.issubset(table_names)

        conn.close()

    def test_creates_views(self, temp_db_path):
        """Verify views are created."""
        conn = init_database(temp_db_path)

        cursor = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='view'"
        )
        view_names = {row[0] for row in cursor.fetchall()}

        assert "v_experiment_data" in view_names
        assert "v_sync_summary" in view_names

        conn.close()

    def test_idempotent(self, temp_db_path):
        """Running init_database twice should not error."""
        conn1 = init_database(temp_db_path)
        conn1.close()

        # Should not raise
        conn2 = init_database(temp_db_path)
        conn2.close()

    def test_creates_parent_directory(self):
        """Database directory should be created if it doesn't exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "subdir" / "nested" / "test.db"
            conn = init_database(db_path)
            assert db_path.exists()
            conn.close()


# =============================================================================
# Unit Tests: log_sync
# =============================================================================


class TestLogSync:
    """Tests for sync logging."""

    def test_logs_successful_sync(self, temp_db):
        """Test logging a successful sync."""
        started_at = datetime.now()
        log_sync(temp_db, "full", "XCS", "24", 5, started_at, "success")

        row = temp_db.execute(
            "SELECT * FROM sync_log ORDER BY id DESC LIMIT 1"
        ).fetchone()

        assert row["sync_type"] == "full"
        assert row["instrument"] == "XCS"
        assert row["run"] == "24"
        assert row["sheets_synced"] == 5
        assert row["status"] == "success"
        assert row["error_message"] is None

    def test_logs_failed_sync_with_error(self, temp_db):
        """Test logging a failed sync with error message."""
        started_at = datetime.now()
        log_sync(temp_db, "incremental", "XCS", "24", 0, started_at, "failed", "API error")

        row = temp_db.execute(
            "SELECT * FROM sync_log ORDER BY id DESC LIMIT 1"
        ).fetchone()

        assert row["status"] == "failed"
        assert row["error_message"] == "API error"
        assert row["sheets_synced"] == 0

    def test_logs_partial_sync(self, temp_db):
        """Test logging a partial sync."""
        started_at = datetime.now()
        log_sync(temp_db, "full", "XCS", "24", 3, started_at, "partial", "Some sheets failed")

        row = temp_db.execute(
            "SELECT * FROM sync_log ORDER BY id DESC LIMIT 1"
        ).fetchone()

        assert row["status"] == "partial"
        assert row["sheets_synced"] == 3


# =============================================================================
# Integration Tests: sync_sheet (mocked)
# =============================================================================


class TestSyncSheetMocked:
    """Integration tests with mocked Smartsheet API."""

    def _create_mock_sheet(self):
        """Create a mock Smartsheet sheet object."""
        mock_sheet = MagicMock()
        mock_sheet.id = 123456789
        mock_sheet.name = "Experiment Closeout 1008275 Powers-Riggs"
        mock_sheet.permalink = "https://smartsheet.com/sheet/123"
        mock_sheet.owner = "owner@example.com"
        mock_sheet.version = 10
        mock_sheet.modified_at = datetime(2024, 1, 15, 10, 30)

        # Mock columns
        mock_col1 = MagicMock()
        mock_col1.id = 1001
        mock_col1.title = "Question"
        mock_col1.type = "TEXT_NUMBER"
        mock_col1.index = 0
        mock_col1.primary = True

        mock_col2 = MagicMock()
        mock_col2.id = 1002
        mock_col2.title = "Response"
        mock_col2.type = "TEXT_NUMBER"
        mock_col2.index = 1
        mock_col2.primary = False

        mock_sheet.columns = [mock_col1, mock_col2]

        # Mock rows
        mock_row = MagicMock()
        mock_row.id = 2001
        mock_row.row_number = 1
        mock_row.parent_id = None
        mock_row.created_at = datetime(2024, 1, 10)
        mock_row.created_by = MagicMock(name="Creator", email="creator@example.com")
        mock_row.created_by.name = "Creator"
        mock_row.modified_at = datetime(2024, 1, 12)
        mock_row.modified_by = MagicMock(name="Modifier", email="modifier@example.com")
        mock_row.modified_by.name = "Modifier"
        mock_row.attachments = []

        # Mock cells
        mock_cell1 = MagicMock()
        mock_cell1.column_id = 1001
        mock_cell1.value = "What was the experiment success rating?"
        mock_cell1.display_value = "What was the experiment success rating?"

        mock_cell2 = MagicMock()
        mock_cell2.column_id = 1002
        mock_cell2.value = "8/10 - Very successful"
        mock_cell2.display_value = "8/10 - Very successful"

        mock_row.cells = [mock_cell1, mock_cell2]
        mock_sheet.rows = [mock_row]

        # No attachments at sheet level
        mock_sheet.attachments = []

        return mock_sheet

    def test_sync_sheet_inserts_data(self, temp_db):
        """Test that sync_sheet inserts data into all tables."""
        mock_sheet = self._create_mock_sheet()

        # Create mock sheet summary (used as first argument)
        mock_summary = MagicMock()
        mock_summary.id = mock_sheet.id
        mock_summary.name = mock_sheet.name

        # Mock the Smartsheet client
        mock_client = MagicMock()
        mock_client.Sheets.get_sheet.return_value = mock_sheet

        # Create temp attachments dir
        with tempfile.TemporaryDirectory() as tmpdir:
            attachments_dir = Path(tmpdir)

            # Call sync_sheet
            result = sync_sheet(
                temp_db, mock_client, mock_summary, "XCS", "24", attachments_dir
            )

            assert result is True

            # Verify sheet was inserted
            sheet_row = temp_db.execute(
                "SELECT * FROM sheets WHERE sheet_id = ?", (mock_sheet.id,)
            ).fetchone()
            assert sheet_row is not None
            assert sheet_row["experiment_id"] == "1008275"
            assert sheet_row["spokesperson"] == "Powers-Riggs"
            assert sheet_row["instrument"] == "XCS"
            assert sheet_row["run"] == "24"

            # Verify columns were inserted
            col_rows = temp_db.execute(
                "SELECT * FROM columns WHERE sheet_id = ?", (mock_sheet.id,)
            ).fetchall()
            assert len(col_rows) == 2

            # Verify row was inserted
            row_rows = temp_db.execute(
                "SELECT * FROM rows WHERE sheet_id = ?", (mock_sheet.id,)
            ).fetchall()
            assert len(row_rows) == 1
            assert row_rows[0]["created_by"] == "Creator"

            # Verify cells were inserted
            cell_rows = temp_db.execute(
                "SELECT * FROM cells WHERE sheet_id = ?", (mock_sheet.id,)
            ).fetchall()
            assert len(cell_rows) == 2

    def test_sync_sheet_upsert(self, temp_db):
        """Test that sync_sheet updates existing data (upsert)."""
        mock_sheet = self._create_mock_sheet()
        mock_summary = MagicMock()
        mock_summary.id = mock_sheet.id
        mock_summary.name = mock_sheet.name

        mock_client = MagicMock()
        mock_client.Sheets.get_sheet.return_value = mock_sheet

        with tempfile.TemporaryDirectory() as tmpdir:
            attachments_dir = Path(tmpdir)

            # First sync
            sync_sheet(temp_db, mock_client, mock_summary, "XCS", "24", attachments_dir)

            # Modify mock and sync again
            mock_sheet.version = 11
            mock_sheet.rows[0].cells[1].value = "9/10 - Excellent"

            # Second sync
            sync_sheet(temp_db, mock_client, mock_summary, "XCS", "24", attachments_dir)

            # Should still have only 1 sheet, 1 row, 2 cells
            sheet_count = temp_db.execute("SELECT COUNT(*) FROM sheets").fetchone()[0]
            assert sheet_count == 1

            row_count = temp_db.execute("SELECT COUNT(*) FROM rows").fetchone()[0]
            assert row_count == 1

            # Cell value should be updated
            cell = temp_db.execute(
                "SELECT value FROM cells WHERE column_id = 1002"
            ).fetchone()
            assert cell["value"] == "9/10 - Excellent"
