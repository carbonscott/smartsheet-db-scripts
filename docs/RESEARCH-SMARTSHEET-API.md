# Smartsheet API Research

## Overview

Smartsheet provides a comprehensive RESTful API that enables programmatic access to manage organizational resources. The API is designed to be simple and intuitive, based on widely accepted standards including REST, JSON, and standard HTTP success/error codes.

**Key Finding**: Yes, Smartsheet has full-featured REST APIs, and they are fully available through the official Python SDK.

## REST API Details

### Base URLs

| Region | Base URL |
|--------|----------|
| Standard | `https://api.smartsheet.com/2.0` |
| Government | `https://api.smartsheetgov.com/2.0` |
| Europe | `https://api.smartsheet.eu/2.0` |
| Australia | `https://api.smartsheet.au/2.0` |

### Access Requirements

- Available to **Business and Enterprise** plan users
- Governed by the Smartsheet Developer Agreement

### Authentication

Two primary authentication methods are supported:

1. **API Access Tokens (API Keys)**
   - Generated in the Smartsheet UI under Personal Settings > API Access
   - Passed as Bearer token in Authorization header
   - Example: `Authorization: Bearer JKlMNOpQ12RStUVwxYZAbcde3F5g6hijklM789`

2. **OAuth 2.0**
   - 3-legged OAuth flow requiring user interaction
   - Best for apps that need user consent
   - Requires app registration in Smartsheet Developer Tools
   - Provides access tokens with expiration and refresh tokens

### Rate Limits

- **300 requests per minute** per access token
- Rate limits vary by license type
- SDKs include built-in retry logic for rate limit errors

## API Capabilities

The Smartsheet API provides endpoints for managing:

| Category | Operations |
|----------|------------|
| **Sheets** | Create, read, update, delete sheets; manage columns, rows, cells |
| **Workspaces & Folders** | Organize content hierarchically |
| **Users & Groups** | Manage team members, create groups, handle permissions |
| **Attachments** | Upload files, attach URLs to sheets/rows/comments |
| **Comments & Discussions** | Create discussions, add comments |
| **Reports & Dashboards** | Access and manage reports and sights |
| **Sharing** | Granular access control for sheets, reports, dashboards |
| **Webhooks** | Event notifications with callback handling |
| **Automation** | Create and manage automation rules |
| **Templates** | Access public and user-created templates |
| **Cross-sheet References** | Link data between sheets |

## Python SDK (`smartsheet-python-sdk`)

### Installation

```bash
pip install smartsheet-python-sdk
```

### Compatibility

- Python 3.7, 3.8, 3.9, 3.10+

### Authentication Setup

**Option 1: Environment Variable (Recommended)**
```python
# Set in shell
export SMARTSHEET_ACCESS_TOKEN="your_token_here"

# In Python
import smartsheet
smart = smartsheet.Smartsheet()  # Automatically uses env var
```

**Option 2: Direct Token**
```python
import smartsheet
smart = smartsheet.Smartsheet(access_token='your_token_here')
```

### SDK Features

- **600+ model classes** representing all Smartsheet entities
- Built-in **retry logic** for rate limit errors
- Comprehensive **logging** support
- **Error handling** with specific exceptions
- Passthrough option for direct API calls

### Key Classes

| Class | Purpose |
|-------|---------|
| `Sheet`, `Workspace`, `Folder` | Container objects |
| `Row`, `Column`, `Cell` | Core sheet elements |
| `User`, `Group` | Team management |
| `Attachment`, `Discussion` | Collaboration features |
| `Event`, `Webhook` | Integration capabilities |
| `Report`, `Sight` | Reporting and dashboards |

### Example Usage

**Initialize client and list sheets:**
```python
import smartsheet

# Initialize client
smart = smartsheet.Smartsheet()
smart.errors_as_exceptions(True)

# List all sheets
response = smart.Sheets.list_sheets()
for sheet in response.data:
    print(f"Sheet: {sheet.name} (ID: {sheet.id})")
```

**Get a specific sheet with all data:**
```python
sheet_id = 1234567890
sheet = smart.Sheets.get_sheet(sheet_id)

# Access columns
for column in sheet.columns:
    print(f"Column: {column.title}")

# Access rows and cells
for row in sheet.rows:
    for cell in row.cells:
        print(f"Cell value: {cell.value}")
```

**Add rows to a sheet:**
```python
new_row = smart.models.Row()
new_row.to_bottom = True
new_row.cells.append({
    'column_id': 123456789,
    'value': 'New Value'
})

response = smart.Sheets.add_rows(sheet_id, [new_row])
```

**Update cells:**
```python
new_cell = smart.models.Cell()
new_cell.column_id = 123456789
new_cell.value = 'Updated Value'

new_row = smart.models.Row()
new_row.id = row_id
new_row.cells.append(new_cell)

response = smart.Sheets.update_rows(sheet_id, [new_row])
```

## Security Best Practices

1. **Never commit API tokens** to version control
2. Use **environment variables** for token storage
3. **Rotate keys** regularly
4. Never expose tokens in client-side code
5. Use secure storage solutions in production

## Official Documentation & Resources

- [Smartsheet Developers Portal](https://developers.smartsheet.com/)
- [API Introduction](https://developers.smartsheet.com/api/smartsheet/introduction)
- [API Reference (OpenAPI)](https://smartsheet.redoc.ly/)
- [Python SDK on GitHub](https://github.com/smartsheet/smartsheet-python-sdk)
- [Python SDK on PyPI](https://pypi.org/project/smartsheet-python-sdk/)
- [Python SDK Documentation](https://smartsheet.github.io/smartsheet-python-sdk/)
- [Authentication Guide](https://developers.smartsheet.com/api/smartsheet/guides/basics/authentication)
- [OAuth Guide](https://developers.smartsheet.com/api/smartsheet/guides/advanced-topics/oauth)

## Additional SDKs

Smartsheet also provides official SDKs for:
- C# (.NET)
- Java
- Node.js

---
*Research compiled: January 2026*
