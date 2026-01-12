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

## Files

| File | Description |
|------|-------------|
| `explore_smartsheet.py` | List sheets and explore closeout data |
| `.env` | Environment variables (not in git) |
| `requirements.txt` | Python dependencies |
