# JSON to CSV Converter

A simple Python script that converts JSON files to CSV with automatic flattening of nested structures.

## Features

- Convert single JSON file to CSV
- Convert all JSON files in a folder (recursive)
- Convert multiple specific JSON files
- Automatically flattens nested JSON structures
- Output CSV files are saved alongside the input files

## Installation

### Option 1: Using uv (Recommended)

No installation needed! Just run the script directly with [uv](https://docs.astral.sh/uv/):

```bash
SINGLE_FILE_PATH=data.json uv run json2csv.py
```

uv automatically handles dependencies.

### Option 2: Traditional pip

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

The script uses environment variables for input. Set exactly one of the following:

### Convert a single file

```bash
# Using uv
SINGLE_FILE_PATH=path/to/file.json uv run json2csv.py

# Using traditional Python
SINGLE_FILE_PATH=path/to/file.json python json2csv.py
```

### Convert all JSON files in a folder (recursive)

```bash
# Using uv
FOLDER_PATH=path/to/folder uv run json2csv.py

# Using traditional Python
FOLDER_PATH=path/to/folder python json2csv.py
```

### Convert multiple specific files

```bash
# Using uv
MULTIPLE_FILE_PATHS="file1.json,file2.json,file3.json" uv run json2csv.py

# Using traditional Python
MULTIPLE_FILE_PATHS="file1.json,file2.json,file3.json" python json2csv.py
```

## Output

- CSV files are created in the same location as the input JSON files
- Output filename matches the input filename with `.csv` extension
- Example: `data.json` → `data.csv`

## How Flattening Works

Nested JSON structures are flattened using underscores as separators:

**Input JSON:**
```json
{
  "user": {
    "name": "Alice",
    "address": {
      "city": "NYC"
    }
  }
}
```

**Output CSV:**
| user_name | user_address_city |
|-----------|-------------------|
| Alice     | NYC               |

## Running Tests

```bash
# Using uv
uv run pytest test_json2csv.py -v

# Using traditional Python
pytest test_json2csv.py -v
```

## License

MIT
