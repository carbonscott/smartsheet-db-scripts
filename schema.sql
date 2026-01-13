-- =============================================================
-- SQLite Schema: Smartsheet Closeout Notes
-- =============================================================
--
-- Design assumptions:
--   - One sheet = one experiment
--   - Periodic refresh with change tracking
--   - Supports integration with other data sources
--
-- Attachment storage:
--   - Metadata stored in 'attachments' table
--   - Files stored at: data/attachments/{sheet_id}/{attachment_id}_{filename}
--
-- =============================================================

-- Track which sheets (experiments) we've fetched
CREATE TABLE IF NOT EXISTS sheets (
    sheet_id        INTEGER PRIMARY KEY,
    sheet_name      TEXT NOT NULL,
    experiment_id   TEXT,                   -- Extracted from sheet name (e.g., "1008275")
    spokesperson    TEXT,                   -- Extracted from sheet name
    instrument      TEXT DEFAULT 'XCS',
    run             TEXT DEFAULT '24',
    permalink       TEXT,
    owner           TEXT,
    row_count       INTEGER,
    version         INTEGER,                -- Smartsheet version number for change detection
    smartsheet_modified_at  TIMESTAMP,      -- Last modified in Smartsheet
    fetched_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Column definitions per sheet (for reference/validation)
CREATE TABLE IF NOT EXISTS columns (
    column_id       INTEGER PRIMARY KEY,
    sheet_id        INTEGER NOT NULL,
    title           TEXT NOT NULL,
    column_type     TEXT,                   -- TEXT_NUMBER, DATE, CHECKBOX, PICKLIST, etc.
    column_index    INTEGER,
    is_primary      INTEGER DEFAULT 0,      -- Boolean: primary column flag
    FOREIGN KEY (sheet_id) REFERENCES sheets(sheet_id) ON DELETE CASCADE
);

-- Row metadata with audit trail
CREATE TABLE IF NOT EXISTS rows (
    row_id          INTEGER PRIMARY KEY,
    sheet_id        INTEGER NOT NULL,
    row_number      INTEGER,                -- Display position in sheet
    parent_row_id   INTEGER,                -- For hierarchical rows (NULL if top-level)
    created_at      TIMESTAMP,
    created_by      TEXT,                   -- User name or email
    modified_at     TIMESTAMP,
    modified_by     TEXT,                   -- User name or email
    FOREIGN KEY (sheet_id) REFERENCES sheets(sheet_id) ON DELETE CASCADE,
    FOREIGN KEY (parent_row_id) REFERENCES rows(row_id)
);

-- Cell data - the actual content
CREATE TABLE IF NOT EXISTS cells (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    sheet_id        INTEGER NOT NULL,
    row_id          INTEGER NOT NULL,
    column_id       INTEGER NOT NULL,
    column_title    TEXT NOT NULL,          -- Denormalized for easier querying
    value           TEXT,                   -- All values stored as TEXT
    display_value   TEXT,                   -- Formatted display value
    FOREIGN KEY (sheet_id) REFERENCES sheets(sheet_id) ON DELETE CASCADE,
    FOREIGN KEY (row_id) REFERENCES rows(row_id) ON DELETE CASCADE,
    FOREIGN KEY (column_id) REFERENCES columns(column_id) ON DELETE CASCADE,
    UNIQUE (row_id, column_id)
);

-- Attachment metadata (files stored in data/attachments/)
CREATE TABLE IF NOT EXISTS attachments (
    attachment_id   INTEGER PRIMARY KEY,
    sheet_id        INTEGER NOT NULL,
    row_id          INTEGER,                -- NULL if sheet-level attachment
    name            TEXT NOT NULL,          -- Original filename
    mime_type       TEXT,
    size_in_kb      INTEGER,
    local_path      TEXT,                   -- Relative path: data/attachments/{sheet_id}/{attachment_id}_{filename}
    smartsheet_url  TEXT,                   -- Download URL (expires)
    created_at      TIMESTAMP,
    created_by      TEXT,
    fetched_at      TIMESTAMP,              -- When we downloaded the file
    FOREIGN KEY (sheet_id) REFERENCES sheets(sheet_id) ON DELETE CASCADE,
    FOREIGN KEY (row_id) REFERENCES rows(row_id) ON DELETE CASCADE
);

-- Sync tracking for incremental updates
CREATE TABLE IF NOT EXISTS sync_log (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    sync_type       TEXT NOT NULL,          -- 'full', 'incremental'
    instrument      TEXT,
    run             TEXT,
    sheets_synced   INTEGER,
    started_at      TIMESTAMP,
    completed_at    TIMESTAMP,
    status          TEXT,                   -- 'success', 'partial', 'failed'
    error_message   TEXT
);

-- =============================================================
-- Indexes for common query patterns
-- =============================================================

-- Find cells by column name (e.g., "Technical Problems")
CREATE INDEX IF NOT EXISTS idx_cells_column_title ON cells(column_title);

-- Find all data for a sheet
CREATE INDEX IF NOT EXISTS idx_cells_sheet ON cells(sheet_id);
CREATE INDEX IF NOT EXISTS idx_rows_sheet ON rows(sheet_id);
CREATE INDEX IF NOT EXISTS idx_columns_sheet ON columns(sheet_id);

-- Find experiments by ID or instrument/run
CREATE INDEX IF NOT EXISTS idx_sheets_experiment ON sheets(experiment_id);
CREATE INDEX IF NOT EXISTS idx_sheets_instrument_run ON sheets(instrument, run);

-- Row hierarchy navigation
CREATE INDEX IF NOT EXISTS idx_rows_parent ON rows(parent_row_id);

-- Attachments lookup
CREATE INDEX IF NOT EXISTS idx_attachments_sheet ON attachments(sheet_id);
CREATE INDEX IF NOT EXISTS idx_attachments_row ON attachments(row_id);

-- =============================================================
-- Views for common queries
-- =============================================================

-- Flat view of experiment data (useful for export/LLM input)
CREATE VIEW IF NOT EXISTS v_experiment_data AS
SELECT
    s.experiment_id,
    s.spokesperson,
    s.instrument,
    s.run,
    r.row_number,
    c.column_title,
    c.value,
    c.display_value,
    r.modified_at AS row_modified_at,
    r.modified_by AS row_modified_by
FROM sheets s
JOIN rows r ON s.sheet_id = r.sheet_id
JOIN cells c ON r.row_id = c.row_id
ORDER BY s.experiment_id, r.row_number, c.column_title;

-- Summary of what's been synced
CREATE VIEW IF NOT EXISTS v_sync_summary AS
SELECT
    instrument,
    run,
    COUNT(*) AS experiment_count,
    MIN(fetched_at) AS first_fetched,
    MAX(fetched_at) AS last_fetched
FROM sheets
GROUP BY instrument, run;

