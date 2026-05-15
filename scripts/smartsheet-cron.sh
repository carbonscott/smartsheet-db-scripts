#!/bin/bash
# Cron wrapper for smartsheet data sync.
# Intended to run daily on sdfcron001.
#
# Usage:
#   0 3 * * * /sdf/group/lcls/ds/dm/apps/dev/tools/smartsheet/scripts/smartsheet-cron.sh

set -euo pipefail
umask 027

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Source environment (sets SMARTSHEET_DATA_DIR, SMARTSHEET_API_KEY, UV_CACHE_DIR)
source "$PROJECT_DIR/env.sh"

CRON_LOG="${SMARTSHEET_DATA_DIR}/cron.log"

{
    echo "========================================"
    echo "Smartsheet sync started: $(date '+%Y-%m-%d %H:%M:%S')"
    echo "Data dir: $SMARTSHEET_DATA_DIR"
    echo "========================================"

    cd "$PROJECT_DIR"
    bash scripts/pull_all.sh

    echo "Smartsheet sync completed: $(date '+%Y-%m-%d %H:%M:%S')"
    echo ""
} >> "$CRON_LOG" 2>&1
