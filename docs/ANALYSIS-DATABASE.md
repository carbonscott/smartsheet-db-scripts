# Experiment Closeout Analysis: Database Method

This guide explains how to analyze LCLS experiment closeout notes using the SQLite database.

## Prerequisites

1. **Environment**: Source the environment before running commands:
   ```bash
   source .env
   ```
2. **Database**: Either use an existing database or ingest data first (see next section)

---

## Data Ingestion

If you don't have a database or need to refresh the data, use the ingestion scripts.

### Step 1: Discover Available Sheets

First, see what closeout sheets are available in Smartsheet:

```bash
source .env && uv run scripts/discover.py
```

This will show:
- Total sheets accessible
- All closeout sheets with their IDs
- Summary by instrument

### Step 2: Ingest Data

#### Option A: Pull All Closeout Sheets (Bulk)

To pull ALL closeout sheets into the database:

```bash
source .env && uv run scripts/pull.py
```

Default behavior pulls sheets matching "closeout" in the name.

#### Option B: Pull by Instrument/Run

To pull sheets for a specific instrument:

```bash
# Pull XCS Run 24 (default)
source .env && uv run scripts/pull.py --instrument XCS --run 24

# Pull MFX sheets
source .env && uv run scripts/pull.py --instrument MFX

# Pull XPP sheets
source .env && uv run scripts/pull.py --instrument XPP
```

#### Option C: Pull Specific Sheets by ID

If you know the specific sheet ID(s):

```bash
# Pull a single sheet
source .env && uv run scripts/pull.py --sheet-id 1234567890

# Pull multiple specific sheets
source .env && uv run scripts/pull.py --sheet-id 1234567890 --sheet-id 9876543210
```

#### Option D: Force Full Refresh

To re-pull all data even if versions haven't changed:

```bash
source .env && uv run scripts/pull.py --full-refresh
```

#### Custom Database Location

By default, data is stored in `data/closeout_notes.db`. To use a different location:

```bash
source .env && uv run scripts/pull.py --db-path /path/to/your/database.db
```

### Verify Ingestion

Check what's in your database:

```bash
sqlite3 data/closeout_notes.db "
SELECT
    COUNT(*) as total_sheets,
    COUNT(DISTINCT experiment_id) as with_exp_id
FROM sheets;
"
```

---

## Database Overview

The database schema:

| Table | Description |
|-------|-------------|
| `sheets` | One row per closeout sheet (metadata) |
| `rows` | One row per sheet row |
| `cells` | Individual cell values |
| `columns` | Column definitions |
| `attachments` | File attachment metadata |
| `sync_log` | Data sync history |

## Quick Start: Explore the Data

```bash
# What instruments/experiments are in the database?
sqlite3 data/closeout_notes.db "
SELECT
    CASE
        WHEN sheet_name LIKE 'MFX%' OR sheet_name LIKE '%MFX%' THEN 'MFX'
        WHEN sheet_name LIKE 'XPP%' OR sheet_name LIKE '%XPP%' THEN 'XPP'
        WHEN sheet_name LIKE 'CXI%' OR sheet_name LIKE '%CXI%' THEN 'CXI'
        WHEN sheet_name LIKE 'MEC%' OR sheet_name LIKE '%MEC%' THEN 'MEC'
        WHEN sheet_name LIKE 'TMO%' OR sheet_name LIKE '%TMO%' THEN 'TMO'
        WHEN sheet_name LIKE 'XCS%' OR sheet_name LIKE '%XCS%' THEN 'XCS'
        WHEN sheet_name LIKE 'ChemRIXS%' THEN 'ChemRIXS'
        WHEN sheet_name LIKE 'UED%' THEN 'UED'
        WHEN experiment_id IS NOT NULL THEN 'XCS-Run24'
        ELSE 'Other'
    END as instrument,
    COUNT(*) as sheet_count
FROM sheets
GROUP BY instrument
ORDER BY sheet_count DESC;
"
```

---

## Filtering by Instrument

### Available Instruments

Common patterns in sheet names:
- `MFX - L-xxxxx - Experiment Closeout`
- `XPP - L-xxxxx - Experiment Closeout`
- `CXI - L-xxxxx - Experiment Closeout`
- `Experiment Closeout MFX L-xxxxx Name`
- `Experiment Closeout 1008xxx Name` (XCS Run 24 format)

### Filter Examples

```sql
-- MFX experiments
SELECT * FROM sheets
WHERE sheet_name LIKE 'MFX%'
   OR sheet_name LIKE 'Experiment Closeout MFX%';

-- XPP experiments
SELECT * FROM sheets
WHERE sheet_name LIKE 'XPP%'
   OR sheet_name LIKE 'Experiment Closeout XPP%';

-- CXI experiments
SELECT * FROM sheets
WHERE sheet_name LIKE 'CXI%'
   OR sheet_name LIKE 'Experiment Closeout CXI%';

-- XCS Run 24 (has experiment_id populated)
SELECT * FROM sheets
WHERE experiment_id IS NOT NULL;

-- Any experiment with L-10xxx ID pattern
SELECT * FROM sheets
WHERE sheet_name LIKE '%L-10%';
```

---

## Analysis Queries (Any Instrument)

Replace `{INSTRUMENT_FILTER}` with your filter condition in the queries below.

### Define Your Filter

```sql
-- Example filters (use ONE of these):

-- For MFX:
-- {INSTRUMENT_FILTER} = (sheet_name LIKE 'MFX%' OR sheet_name LIKE '%MFX%')

-- For XCS Run 24:
-- {INSTRUMENT_FILTER} = (experiment_id IS NOT NULL)

-- For all data:
-- {INSTRUMENT_FILTER} = (1=1)
```

### 1. List Experiments

```sql
SELECT DISTINCT
    sheet_id,
    sheet_name,
    experiment_id,
    spokesperson
FROM sheets
WHERE {INSTRUMENT_FILTER}
ORDER BY sheet_name;
```

### 2. Technical Issues by Topic

```sql
SELECT topic.value as topic, COUNT(DISTINCT r.row_id) as issue_count
FROM rows r
JOIN cells cat ON r.row_id = cat.row_id AND cat.column_title = 'Categories'
JOIN cells topic ON r.row_id = topic.row_id AND topic.column_title = 'Topics'
JOIN cells com ON r.row_id = com.row_id AND com.column_title = 'Comment'
JOIN sheets s ON r.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND cat.value = 'Technical Issues'
  AND com.value IS NOT NULL
  AND LOWER(com.value) NOT IN ('none', 'n/a', 'na', 'no', '')
  AND LENGTH(com.value) > 5
GROUP BY topic.value
ORDER BY issue_count DESC;
```

### 3. Keyword Frequency Analysis

```sql
-- Replace {INSTRUMENT_FILTER} with your condition
-- Replace {KEYWORD} with: sample, laser, beam, daq, timing, detector, etc.

SELECT '{KEYWORD}' as keyword, COUNT(*) as count
FROM cells c
JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND c.column_title = 'Comment'
  AND LOWER(c.value) LIKE '%{KEYWORD}%';
```

**Complete keyword analysis:**

```sql
-- For MFX (replace filter as needed)
SELECT 'sample' as kw, COUNT(*) FROM cells c JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE (s.sheet_name LIKE 'MFX%' OR s.sheet_name LIKE '%MFX%') AND c.column_title = 'Comment' AND LOWER(c.value) LIKE '%sample%'
UNION ALL SELECT 'laser', COUNT(*) FROM cells c JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE (s.sheet_name LIKE 'MFX%' OR s.sheet_name LIKE '%MFX%') AND c.column_title = 'Comment' AND LOWER(c.value) LIKE '%laser%'
UNION ALL SELECT 'beam', COUNT(*) FROM cells c JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE (s.sheet_name LIKE 'MFX%' OR s.sheet_name LIKE '%MFX%') AND c.column_title = 'Comment' AND LOWER(c.value) LIKE '%beam%'
UNION ALL SELECT 'daq', COUNT(*) FROM cells c JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE (s.sheet_name LIKE 'MFX%' OR s.sheet_name LIKE '%MFX%') AND c.column_title = 'Comment' AND LOWER(c.value) LIKE '%daq%'
UNION ALL SELECT 'timing', COUNT(*) FROM cells c JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE (s.sheet_name LIKE 'MFX%' OR s.sheet_name LIKE '%MFX%') AND c.column_title = 'Comment' AND LOWER(c.value) LIKE '%timing%'
ORDER BY count DESC;
```

### 4. Safety Issues

```sql
SELECT s.sheet_name, topic.value as topic, com.value as comment
FROM rows r
JOIN cells cat ON r.row_id = cat.row_id AND cat.column_title = 'Categories'
JOIN cells topic ON r.row_id = topic.row_id AND topic.column_title = 'Topics'
JOIN cells com ON r.row_id = com.row_id AND com.column_title = 'Comment'
JOIN sheets s ON r.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND cat.value = 'Safety'
  AND com.value IS NOT NULL
  AND LOWER(com.value) NOT IN ('none', 'n/a', '')
  AND LENGTH(com.value) > 5
ORDER BY s.sheet_name;
```

### 5. Engineering Concerns

```sql
SELECT s.sheet_name, topic.value as topic, com.value as comment
FROM rows r
JOIN cells cat ON r.row_id = cat.row_id AND cat.column_title = 'Categories'
JOIN cells topic ON r.row_id = topic.row_id AND topic.column_title = 'Topics'
JOIN cells com ON r.row_id = com.row_id AND com.column_title = 'Comment'
JOIN sheets s ON r.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND cat.value = 'Engineering'
  AND com.value IS NOT NULL
  AND LOWER(com.value) NOT IN ('none', 'n/a', '', 'not really', 'nothing')
  AND LENGTH(com.value) > 5
ORDER BY s.sheet_name;
```

### 6. Success Ratings

```sql
SELECT s.sheet_name, com.value as rating
FROM rows r
JOIN cells topic ON r.row_id = topic.row_id AND topic.column_title = 'Topics'
JOIN cells com ON r.row_id = com.row_id AND com.column_title = 'Comment'
JOIN sheets s ON r.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND topic.value LIKE '%Rate the experiment%'
  AND com.value IS NOT NULL
ORDER BY CAST(com.value AS REAL) DESC;
```

### 7. Messages to Management

```sql
SELECT s.sheet_name, com.value as message
FROM rows r
JOIN cells topic ON r.row_id = topic.row_id AND topic.column_title = 'Topics'
JOIN cells com ON r.row_id = com.row_id AND com.column_title = 'Comment'
JOIN sheets s ON r.sheet_id = s.sheet_id
WHERE {INSTRUMENT_FILTER}
  AND (topic.value LIKE '%message to management%' OR topic.value LIKE '%need the most%')
  AND com.value IS NOT NULL
  AND LENGTH(com.value) > 10
ORDER BY s.sheet_name;
```

---

## Common Pitfalls

### 1. Forgetting the Instrument Filter
**Wrong:** Counting all instruments when you want just one
```sql
SELECT COUNT(*) FROM cells WHERE column_title = 'Comment';
-- Returns ALL instruments!
```

**Correct:** Always join with sheets and filter
```sql
SELECT COUNT(*) FROM cells c
JOIN sheets s ON c.sheet_id = s.sheet_id
WHERE s.sheet_name LIKE 'MFX%' AND c.column_title = 'Comment';
```

### 2. LIKE vs Word Boundary
SQL `LIKE '%beam%'` matches "beamtime", "beam", "sunbeam".
For exact word matching, post-process results in Python.

### 3. Case Sensitivity
Always use `LOWER()` for case-insensitive matching:
```sql
WHERE LOWER(c.value) LIKE '%daq%'
```

---

## Export Results

### To CSV
```bash
sqlite3 -header -csv data/closeout_notes.db "
SELECT sheet_name, experiment_id, spokesperson
FROM sheets
WHERE sheet_name LIKE 'MFX%';
" > reports/mfx_experiments.csv
```

### To Markdown Table
```bash
sqlite3 -header -separator '|' data/closeout_notes.db "
SELECT sheet_name, experiment_id, spokesperson
FROM sheets
WHERE sheet_name LIKE 'MFX%';
" | sed 's/^/| /; s/$/ |/' > reports/mfx_experiments.md
```

---

## Summary: Complete Workflow

1. **Discover** what sheets are available:
   ```bash
   source .env && uv run scripts/discover.py
   ```

2. **Ingest** data for your instrument:
   ```bash
   source .env && uv run scripts/pull.py --instrument MFX
   ```

3. **Verify** the data:
   ```bash
   sqlite3 data/closeout_notes.db "SELECT COUNT(*) FROM sheets WHERE sheet_name LIKE 'MFX%';"
   ```

4. **Analyze** using SQL queries from this guide

5. **Export** results to `reports/`
