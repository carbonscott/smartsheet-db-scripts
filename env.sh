#!/bin/bash
# Environment configuration for smartsheet-db-scripts.
# Sources env.local for deployment-specific overrides.

# Add shared uv to PATH (needed for users without personal uv)
export PATH="/sdf/group/lcls/ds/dm/apps/dev/bin:$PATH"

export SMARTSHEET_APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export SMARTSHEET_DATA_DIR="${SMARTSHEET_DATA_DIR:-$SMARTSHEET_APP_DIR/data}"
export UV_CACHE_DIR="${UV_CACHE_DIR:-$SMARTSHEET_APP_DIR/.uv-cache}"

# Source env.local for deployment-specific overrides
if [[ -f "$SMARTSHEET_APP_DIR/env.local" ]]; then
    source "$SMARTSHEET_APP_DIR/env.local"
fi

# Load API key from file if SMARTSHEET_KEY_FILE is set
if [[ -n "$SMARTSHEET_KEY_FILE" && -f "$SMARTSHEET_KEY_FILE" ]]; then
    export SMARTSHEET_API_KEY="$(cat "$SMARTSHEET_KEY_FILE")"
fi
