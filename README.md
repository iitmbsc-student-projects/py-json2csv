# JSON to CSV Converter

A simple Python script that converts JSON files to CSV with automatic flattening of nested structures.

## Features

- Convert one or more JSON files to CSV
- Automatically flattens nested JSON structures
- Output CSV files are saved alongside the input files
- Works with bash glob patterns (`**/*.json`)

## Installation

### Option 1: Using uv (Recommended)

No installation needed! Just run the script directly with [uv](https://docs.astral.sh/uv/):

```bash
uv run json2csv.py data.json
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

Pass JSON files as arguments:

```bash
# Single file
uv run json2csv.py data.json
python json2csv.py data.json

# Multiple files
uv run json2csv.py file1.json file2.json file3.json
python json2csv.py file1.json file2.json file3.json

# All JSON files in current directory
uv run json2csv.py *.json
python json2csv.py *.json

# All JSON files recursively (bash expands this)
uv run json2csv.py **/*.json
python json2csv.py **/*.json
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
