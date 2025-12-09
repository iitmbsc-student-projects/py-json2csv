#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas"]
# ///
"""Convert JSON files to CSV with automatic flattening of nested structures."""

import json
import sys
from pathlib import Path

import pandas as pd


def convert_json_to_csv(json_path: Path) -> None:
    """Read JSON file, flatten nested structures, and write to CSV."""
    with open(json_path) as f:
        data = json.load(f)

    if not isinstance(data, (dict, list)):
        data = [{"value": data}]
    elif isinstance(data, list) and data and not isinstance(data[0], dict):
        data = [{"value": item} for item in data]
    elif isinstance(data, dict):
        data = [data]

    df = pd.json_normalize(data, sep="_")
    df.to_csv(json_path.with_suffix(".csv"), index=False)
    print(f"Converted: {json_path} -> {json_path.with_suffix('.csv')}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json2csv.py <file.json> [file2.json ...]")
        print("       python json2csv.py **/*.json")
        sys.exit(1)

    for path in sys.argv[1:]:
        convert_json_to_csv(Path(path))
