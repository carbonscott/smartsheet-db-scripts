#!/bin/bash
# Pull all closeout data from Smartsheet by walking the workspace folder tree.
#
# Replaces the prior static SHEET_IDS list (which froze on 2026-01-12 and
# silently dropped new sheets) and also fixes the long-standing bug where
# instrument/run were never passed to pull.py.
#
# Usage:
#   source env.sh && bash scripts/pull_all.sh [--full-refresh]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

if [[ -z "${SMARTSHEET_DATA_DIR:-}" ]]; then
    source "$PROJECT_DIR/env.sh"
fi

cd "$PROJECT_DIR"

DB_PATH="$SMARTSHEET_DATA_DIR/closeout_notes.db"

exec uv run --frozen scripts/walk_and_pull.py --db-path "$DB_PATH" "$@"
