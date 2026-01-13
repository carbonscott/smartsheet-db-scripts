# Smartsheet Data Ingestion

Tools for accessing LCLS experiment closeout data from Smartsheet.

## Environment Setup

This project uses [uv](https://github.com/astral-sh/uv) for Python package management.

**Install dependencies:**
```bash
source .env && uv sync
```

The `.env` file contains:
- `SMARTSHEET_API_KEY` - API token for Smartsheet access
- `UV_CACHE_DIR` - Cache location for uv packages

## Running Scripts

Always source `.env` before running to set the UV cache directory:

```bash
source .env && uv run <script.py>
```

**Example:**
```bash
source .env && uv run explore_smartsheet.py
```

## Data Ingestion

### Discover Available Sheets

List all closeout sheets accessible via the API:

```bash
source .env && uv run scripts/discover.py
```

### Pull Single Instrument/Run

```bash
source .env && uv run scripts/pull.py --instrument XCS --run 24
```

### Pull Specific Sheet by ID

```bash
source .env && uv run scripts/pull.py --sheet-id 2712688358543236
```

### Pull All Closeout Data

Pull all 387 closeout sheets (takes a while):

```bash
source .env && bash scripts/pull_all.sh
```

### Force Re-pull (Ignore Cache)

```bash
source .env && uv run scripts/pull.py --full-refresh
```

### Verify Data

```bash
sqlite3 data/closeout_notes.db "SELECT * FROM v_sync_summary"
sqlite3 data/closeout_notes.db "SELECT experiment_id, spokesperson, instrument FROM sheets LIMIT 10"
```

## Files

| File | Description |
|------|-------------|
| `explore_smartsheet.py` | List sheets and explore closeout data |
| `scripts/discover.py` | Discover all closeout sheets |
| `scripts/pull.py` | Pull data into SQLite database |
| `scripts/pull_all.sh` | Pull all closeout sheets |
| `schema.sql` | SQLite database schema |
| `data/closeout_notes.db` | SQLite database (created by pull) |
| `data/attachments/` | Downloaded attachments |
| `.env` | Environment variables (not in git) |
| `requirements.txt` | Python dependencies |
