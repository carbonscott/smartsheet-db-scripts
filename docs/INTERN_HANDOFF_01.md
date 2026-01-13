# Intern Hand-off: Smartsheet Data Exploration & API Setup

## Background

Mark has demonstrated that LCLS experiment closeout notes stored in Smartsheet can be processed using AI to extract valuable insights (technical problems, safety issues, engineering concerns, etc.). See `externals/email_mark.md` for the full example.

**Our goal:** Programmatically access this data via the Smartsheet API and ingest it into SQLite for further analysis.

**Your focus:** XCS instrument closeout notes (Run 24)

---

## Task 1: Access Smartsheet and Verify Data Exists

**Objective:** Confirm you can access the experiment closeout data in Smartsheet.

**Steps:**

1. Log into Smartsheet at https://app.smartsheet.com
   - Use your SLAC/organization credentials

2. Navigate to the closeout notes:
   ```
   Run 24 Experiments > XCS > Experiment Closeout
   ```

3. Verify the following data exists:
   - [ ] Can you see closeout sheets for experiments like 1008275, 1008365, 1008367, etc.?
   - [ ] What columns/fields are available in each sheet?
   - [ ] How many total XCS closeout sheets exist?

4. Document your findings:
   - List all available sheets
   - Note the column headers/field names
   - Take screenshots if helpful

---

## Task 2: Obtain Smartsheet API Key

**Objective:** Generate a personal API token to access Smartsheet data programmatically.

**Steps:**

1. Log into Smartsheet web interface

2. Click on your **profile icon** (bottom-left corner)

3. Select **Personal Settings** (or **Account**)

4. Navigate to **API Access** or **Apps & Integrations**

5. Click **Generate new access token**
   - Give it a descriptive name (e.g., "LCLS Data Ingestion")
   - Copy and save the token securely (you won't see it again!)

6. **Security notes:**
   - Never commit the API key to git
   - Store it in an environment variable or secure config file
   - The token has the same permissions as your account

**Reference:** [Smartsheet API Authentication Docs](https://smartsheet.redoc.ly/tag/apiAccessAuthentication)

---

## Task 3: Initial API Exploration (Optional)

**Objective:** Test that the API key works.

**Steps:**

1. Install the Smartsheet Python SDK:
   ```bash
   pip install smartsheet-python-sdk
   ```

2. Test basic connectivity:
   ```python
   import smartsheet

   # Replace with your API token
   smart = smartsheet.Smartsheet('YOUR_API_TOKEN')

   # List all sheets you have access to
   response = smart.Sheets.list_sheets()
   for sheet in response.data:
       print(f"{sheet.name}: {sheet.id}")
   ```

3. Document:
   - [ ] Does authentication work?
   - [ ] Can you see the experiment closeout sheets?
   - [ ] What are the sheet IDs we need?

---

## Deliverables Checklist

When complete, please report back with:

1. [ ] **Access confirmation:** Can you access `Run 24 Experiments > XCS > Experiment Closeout`?
2. [ ] **Data inventory:** List of available sheets and their fields/columns
3. [ ] **API key:** Confirm you have generated an API token (do NOT share the actual token)
4. [ ] **API test:** Results of basic connectivity test (if attempted)
5. [ ] **Questions/Blockers:** Any issues encountered

---

## Reference: Expected Data Fields

Based on Mark's example, the closeout notes should contain information about:

- Experiment ID and Spokesperson name
- LCLS POC (Point of Contact) for each experiment
- Technical problems encountered
- Safety issues reported
- Engineering concerns and suggestions
- Experiment success ratings

---

## Questions?

If you run into issues or need clarification, reach out to Cong.
