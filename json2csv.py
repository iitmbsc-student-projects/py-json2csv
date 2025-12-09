#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas"]
# ///
"""Convert JSON files to CSV with automatic flattening of nested structures."""

import json
import os
from pathlib import Path

import pandas as pd


def get_input_files() -> list[Path]:
    """Get input files from environment variables. Exactly one must be set."""
    env_vars = {
        "SINGLE_FILE_PATH": os.environ.get("SINGLE_FILE_PATH"),
        "FOLDER_PATH": os.environ.get("FOLDER_PATH"),
        "MULTIPLE_FILE_PATHS": os.environ.get("MULTIPLE_FILE_PATHS"),
    }
    set_vars = {k: v for k, v in env_vars.items() if v}

    if len(set_vars) == 0:
        raise ValueError("No input specified. Set one of: SINGLE_FILE_PATH, FOLDER_PATH, MULTIPLE_FILE_PATHS")
    if len(set_vars) > 1:
        raise ValueError(f"Multiple inputs specified: {', '.join(set_vars.keys())}. Set only one.")

    var_name, value = next(iter(set_vars.items()))

    if var_name == "SINGLE_FILE_PATH":
        return [Path(value)]
    elif var_name == "FOLDER_PATH":
        return list(Path(value).rglob("*.json"))
    else:
        return [Path(p.strip()) for p in value.split(",")]


def convert_json_to_csv(json_path: Path) -> None:
    """Read JSON file, flatten nested structures, and write to CSV."""
    with open(json_path) as f:
        data = json.load(f)

    # Handle primitives and arrays of primitives
    if not isinstance(data, (dict, list)):
        data = [{"value": data}]
    elif isinstance(data, list) and data and not isinstance(data[0], dict):
        data = [{"value": item} for item in data]
    elif isinstance(data, dict):
        data = [data]

    df = pd.json_normalize(data, sep="_")
    df.to_csv(json_path.with_suffix(".csv"), index=False)
    print(f"Converted: {json_path} -> {json_path.with_suffix('.csv')}")


def main() -> None:
    """Main entry point."""
    files = get_input_files()
    if not files:
        print("No JSON files found.")
        return
    for json_file in files:
        convert_json_to_csv(json_file)


if __name__ == "__main__":
    main()
