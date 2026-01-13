#!/usr/bin/env python3
"""
Discover available closeout sheets and their instrument/run combinations.

This script connects to the Smartsheet API and lists all closeout sheets,
extracting instrument and run information where possible.
"""

import os
from pathlib import Path
from collections import defaultdict

from dotenv import load_dotenv
import smartsheet


def get_smartsheet_client() -> smartsheet.Smartsheet:
    """Initialize Smartsheet client with API key from .env."""
    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(env_path)

    api_key = os.getenv("SMARTSHEET_API_KEY")
    if not api_key:
        raise ValueError("SMARTSHEET_API_KEY not found in .env file")

    client = smartsheet.Smartsheet(api_key)
    client.errors_as_exceptions(True)
    return client


def main():
    """Discover and list all closeout sheets."""
    print("Smartsheet Discovery")
    print("=" * 60)

    client = get_smartsheet_client()
    print("Connected to Smartsheet API\n")

    # List all sheets
    response = client.Sheets.list_sheets(include_all=True)
    all_sheets = response.data

    print(f"Total sheets accessible: {len(all_sheets)}\n")

    # Find closeout sheets
    closeout_sheets = []
    for sheet in all_sheets:
        name_lower = sheet.name.lower()
        if "closeout" in name_lower or "close out" in name_lower:
            closeout_sheets.append(sheet)

    print("=" * 60)
    print(f"CLOSEOUT SHEETS FOUND: {len(closeout_sheets)}")
    print("=" * 60)

    if not closeout_sheets:
        print("\nNo closeout sheets found.")
        return

    # Display all closeout sheets
    print("\nAll closeout sheets:")
    for sheet in closeout_sheets:
        print(f"\n  {sheet.name}")
        print(f"    ID: {sheet.id}")

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"\nTotal closeout sheets: {len(closeout_sheets)}")
    print("\nSheet IDs for pull.py --sheet-id:")
    for sheet in closeout_sheets:
        print(f"  {sheet.id}  # {sheet.name}")


if __name__ == "__main__":
    main()
