# Experiment Closeout Analysis: Live API Method

This guide explains how to analyze LCLS experiment closeout notes by querying the Smartsheet API directly.

## Prerequisites

1. **API Key**: Ensure `SMARTSHEET_API_KEY` is set in the `.env` file
2. **Environment**: Source the environment before running commands:
   ```bash
   source .env
   ```

## Quick Start: Discover Available Sheets

List all closeout sheets across all instruments:
```bash
source .env && uv run python -c "
import os
import smartsheet
from dotenv import load_dotenv
from collections import Counter

load_dotenv()
client = smartsheet.Smartsheet(os.getenv('SMARTSHEET_API_KEY'))

response = client.Sheets.list_sheets(include_all=True)
closeout_sheets = [s for s in response.data if 'closeout' in s.name.lower()]

# Count by instrument
instruments = Counter()
for s in closeout_sheets:
    parts = s.name.split(' - ')
    prefix = parts[0] if len(parts) >= 2 else 'Other'
    instruments[prefix] += 1

print(f'Total closeout sheets: {len(closeout_sheets)}')
print('\nBy instrument:')
for instr, count in instruments.most_common():
    print(f'  {instr}: {count}')
"
```

## Filtering by Instrument

### Available Instruments
Common LCLS instruments in the closeout system:
- **MFX** - Macromolecular Femtosecond Crystallography
- **XPP** - X-ray Pump Probe
- **CXI** - Coherent X-ray Imaging
- **XCS** - X-ray Correlation Spectroscopy
- **MEC** - Matter in Extreme Conditions
- **TMO** - Time-resolved Molecular and Optical Science
- **TXI** - Tender X-ray Instrument
- **UED** - Ultrafast Electron Diffraction
- **ChemRIXS** - Chemistry RIXS

### Filter by Instrument Prefix
```python
# Replace INSTRUMENT with your target (MFX, XPP, CXI, XCS, MEC, TMO, etc.)
INSTRUMENT = 'MFX'

instrument_sheets = [s for s in closeout_sheets
                     if s.name.startswith(f'{INSTRUMENT} -')
                     or s.name.startswith(f'Experiment Closeout {INSTRUMENT}')]
```

### Filter by Experiment ID Pattern
```python
import re

# For sheets with experiment IDs like "L-10xxx" or "X-10xxx"
pattern = r'L-10\d{3}'  # Adjust pattern as needed
matching_sheets = [s for s in closeout_sheets if re.search(pattern, s.name)]
```

### Filter by Run (if encoded in sheet name)
```python
# Some sheets may include run info in the name
run_number = '24'
run_sheets = [s for s in closeout_sheets if f'Run {run_number}' in s.name]
```

## Fetching Sheet Data

```python
# Get full sheet data
sheet = client.Sheets.get_sheet(sheet_id)

# Build column lookup
col_titles = {col.id: col.title for col in sheet.columns}

# Extract row data
for row in sheet.rows:
    row_data = {}
    for cell in row.cells:
        if cell.value:
            col_name = col_titles.get(cell.column_id, 'Unknown')
            row_data[col_name] = str(cell.value)

    # Access standard fields
    category = row_data.get('Categories', '')
    topic = row_data.get('Topics', '')
    comment = row_data.get('Comment', '')
```

## Complete Analysis Script (Any Instrument)

```bash
source .env && uv run python -c "
import os
import re
import smartsheet
from dotenv import load_dotenv
from collections import Counter

load_dotenv()
client = smartsheet.Smartsheet(os.getenv('SMARTSHEET_API_KEY'))

# ============================================================
# CONFIGURE YOUR ANALYSIS HERE
# ============================================================
INSTRUMENT = 'MFX'  # Change to: MFX, XPP, CXI, XCS, MEC, TMO, etc.
# ============================================================

# Get all closeout sheets
response = client.Sheets.list_sheets(include_all=True)
closeout_sheets = [s for s in response.data if 'closeout' in s.name.lower()]

# Filter by instrument
target_sheets = [s for s in closeout_sheets
                 if s.name.startswith(f'{INSTRUMENT} -')
                 or s.name.startswith(f'Experiment Closeout {INSTRUMENT}')]

print(f'Analyzing {len(target_sheets)} {INSTRUMENT} closeout sheets...')

if not target_sheets:
    print(f'No sheets found for {INSTRUMENT}')
    exit()

# Collect data
all_comments = []
technical_issues = []
safety_issues = []
experiments = []

for i, sheet_summary in enumerate(target_sheets):
    if i % 10 == 0:
        print(f'Progress: {i}/{len(target_sheets)}')

    # Extract experiment info from sheet name
    match = re.search(r'(L-\d+|X-\d+|\d{7})', sheet_summary.name)
    exp_id = match.group(1) if match else 'Unknown'
    experiments.append({'id': exp_id, 'name': sheet_summary.name})

    sheet = client.Sheets.get_sheet(sheet_summary.id)
    col_titles = {col.id: col.title for col in sheet.columns}

    for row in sheet.rows:
        row_data = {col_titles.get(c.column_id): str(c.value)
                    for c in row.cells if c.value}

        category = row_data.get('Categories', '')
        comment = row_data.get('Comment', '')

        if comment and len(comment) > 5:
            all_comments.append(comment)

            if category == 'Technical Issues':
                if comment.lower() not in ['none', 'n/a', '']:
                    technical_issues.append(row_data)

            if category == 'Safety':
                if comment.lower() not in ['none', 'n/a', '']:
                    safety_issues.append(row_data)

# Results
print(f'\n{\"=\" * 60}')
print(f'{INSTRUMENT} ANALYSIS RESULTS')
print(f'{\"=\" * 60}')
print(f'Experiments: {len(experiments)}')
print(f'Technical issues: {len(technical_issues)}')
print(f'Safety issues: {len(safety_issues)}')

# Keyword analysis
text = ' '.join(all_comments).lower()
keywords = ['sample', 'beam', 'laser', 'daq', 'timing', 'detector', 'alignment']
print(f'\nKeyword Frequency:')
for kw in keywords:
    count = len(re.findall(r'\b' + kw + r'\b', text))
    if count > 0:
        print(f'  {kw}: {count}')

# Top technical topics
print(f'\nTop Technical Issue Topics:')
topic_counts = Counter(i.get('Topics', 'Unknown') for i in technical_issues)
for topic, count in topic_counts.most_common(5):
    print(f'  {topic[:50]}: {count}')
"
```

## Analysis Sections (Mark's Framework)

### 1. List Experiments and POCs
```python
for sheet_summary in target_sheets:
    # Extract ID from name patterns like "MFX - L-10152 - Experiment Closeout"
    match = re.search(r'(L-\d+|X-\d+|\d{7})\s+(\w+)', sheet_summary.name)
    if match:
        print(f'{match.group(1)} | {match.group(2)}')
```

### 2. Extract Technical Issues
Filter by `Categories == 'Technical Issues'`

### 3. Keyword Frequency Analysis
```python
import re
keywords = ['laser', 'daq', 'sample', 'timing', 'beam', 'detector', 'alignment', 'motor', 's3df']
for kw in keywords:
    count = len(re.findall(r'\b' + kw + r'\b', all_text.lower()))
    print(f'{kw}: {count}')
```

### 4. Extract Safety Issues
Filter by `Categories == 'Safety'`

### 5. Extract Engineering Concerns
Filter by `Categories == 'Engineering'`

### 6. Extract Success Ratings
Filter by `Topics LIKE '%Rate the experiment%'`

## Rate Limits

The Smartsheet API has rate limits. For large analyses:
- Add delays between requests: `time.sleep(0.5)`
- Cache results locally
- Consider using the database method for bulk analysis

## Output

Save results to `reports/` directory:
```python
with open(f'reports/{INSTRUMENT}_analysis.md', 'w') as f:
    f.write(f'# {INSTRUMENT} Closeout Analysis\n\n')
    f.write(f'Experiments: {len(experiments)}\n')
    # ... write analysis results
```
