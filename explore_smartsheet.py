#!/usr/bin/env python3
"""
Smartsheet Data Exploration Script

This script connects to Smartsheet API and explores the XCS Experiment Closeout sheets.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import smartsheet


def load_api_key():
    """Load API key from .env file."""
    env_path = Path(__file__).parent / ".env"
    load_dotenv(env_path)

    api_key = os.getenv("SMARTSHEET_API_KEY")
    if not api_key:
        raise ValueError("SMARTSHEET_API_KEY not found in .env file")
    return api_key


def list_all_sheets(client):
    """List all accessible sheets."""
    print("\n" + "=" * 60)
    print("ALL ACCESSIBLE SHEETS")
    print("=" * 60)

    response = client.Sheets.list_sheets(include_all=True)
    sheets = response.data

    print(f"\nTotal sheets accessible: {len(sheets)}\n")

    for sheet in sheets:
        print(f"  - {sheet.name}")
        print(f"    ID: {sheet.id}")
        print()

    return sheets


def find_xcs_closeout_sheets(sheets):
    """Filter sheets to find XCS Experiment Closeout sheets."""
    print("\n" + "=" * 60)
    print("XCS EXPERIMENT CLOSEOUT SHEETS")
    print("=" * 60)

    closeout_sheets = []
    for sheet in sheets:
        name_lower = sheet.name.lower()
        if "closeout" in name_lower or "close out" in name_lower:
            closeout_sheets.append(sheet)
            print(f"\n  Found: {sheet.name}")
            print(f"    ID: {sheet.id}")

    print(f"\n  Total closeout sheets found: {len(closeout_sheets)}")
    return closeout_sheets


def explore_sheet_data(client, sheet_id, sheet_name):
    """Fetch and display data from a specific sheet."""
    print("\n" + "=" * 60)
    print(f"SAMPLE DATA FROM: {sheet_name}")
    print("=" * 60)

    sheet = client.Sheets.get_sheet(sheet_id)

    # Display column structure
    print("\n--- COLUMNS ---")
    columns = {col.id: col.title for col in sheet.columns}
    for col_id, col_title in columns.items():
        print(f"  - {col_title} (ID: {col_id})")

    # Display first few rows
    print(f"\n--- DATA ROWS (showing first 5 of {len(sheet.rows)} total) ---")
    for i, row in enumerate(sheet.rows[:5]):
        print(f"\nRow {i + 1}:")
        for cell in row.cells:
            col_name = columns.get(cell.column_id, "Unknown")
            value = cell.value if cell.value else "(empty)"
            if value and len(str(value)) > 80:
                value = str(value)[:80] + "..."
            print(f"    {col_name}: {value}")

    return sheet


def main():
    print("Smartsheet Data Exploration")
    print("=" * 60)

    # Load API key
    api_key = load_api_key()
    print("API key loaded from .env")

    # Initialize client
    client = smartsheet.Smartsheet(api_key)
    client.errors_as_exceptions(True)
    print("Smartsheet client initialized")

    # List all sheets
    sheets = list_all_sheets(client)

    # Find XCS Closeout sheets
    closeout_sheets = find_xcs_closeout_sheets(sheets)

    # Explore the first closeout sheet if found
    if closeout_sheets:
        first_sheet = closeout_sheets[0]
        explore_sheet_data(client, first_sheet.id, first_sheet.name)
    else:
        print("\nNo closeout sheets found. Exploring first available sheet...")
        if sheets:
            explore_sheet_data(client, sheets[0].id, sheets[0].name)

    print("\n" + "=" * 60)
    print("Exploration complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
