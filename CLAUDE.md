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

## Reference Documentation

- Smartsheet Python SDK source and docs: `externals/smartsheet-python-sdk/`
- API research notes: `docs/RESEARCH-SMARTSHEET-API.md`
