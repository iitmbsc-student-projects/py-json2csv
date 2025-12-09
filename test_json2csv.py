# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "pytest"]
# ///
"""Unit tests for json2csv.py"""

import csv
from pathlib import Path

import pytest

from json2csv import convert_json_to_csv, get_input_files


class TestGetInputFiles:
    """Tests for get_input_files function."""

    def test_no_env_vars_set(self, monkeypatch):
        """Should raise error when no env vars are set."""
        monkeypatch.delenv("SINGLE_FILE_PATH", raising=False)
        monkeypatch.delenv("FOLDER_PATH", raising=False)
        monkeypatch.delenv("MULTIPLE_FILE_PATHS", raising=False)

        with pytest.raises(ValueError, match="No input specified"):
            get_input_files()

    def test_multiple_env_vars_set(self, monkeypatch):
        """Should raise error when multiple env vars are set."""
        monkeypatch.setenv("SINGLE_FILE_PATH", "/path/to/file.json")
        monkeypatch.setenv("FOLDER_PATH", "/path/to/folder")
        monkeypatch.delenv("MULTIPLE_FILE_PATHS", raising=False)

        with pytest.raises(ValueError, match="Multiple inputs specified"):
            get_input_files()

    def test_single_file_path(self, monkeypatch):
        """Should return single file path."""
        monkeypatch.setenv("SINGLE_FILE_PATH", "/path/to/file.json")
        monkeypatch.delenv("FOLDER_PATH", raising=False)
        monkeypatch.delenv("MULTIPLE_FILE_PATHS", raising=False)

        result = get_input_files()
        assert result == [Path("/path/to/file.json")]

    def test_folder_path(self, monkeypatch, tmp_path):
        """Should return all JSON files in folder recursively."""
        # Create test JSON files including nested ones
        (tmp_path / "a.json").write_text("{}")
        (tmp_path / "b.json").write_text("{}")
        (tmp_path / "c.txt").write_text("")  # Should be ignored
        subdir = tmp_path / "subdir"
        subdir.mkdir()
        (subdir / "nested.json").write_text("{}")

        monkeypatch.delenv("SINGLE_FILE_PATH", raising=False)
        monkeypatch.setenv("FOLDER_PATH", str(tmp_path))
        monkeypatch.delenv("MULTIPLE_FILE_PATHS", raising=False)

        result = get_input_files()
        assert len(result) == 3  # a.json, b.json, subdir/nested.json
        assert all(p.suffix == ".json" for p in result)

    def test_multiple_file_paths(self, monkeypatch):
        """Should return comma-separated file paths."""
        monkeypatch.delenv("SINGLE_FILE_PATH", raising=False)
        monkeypatch.delenv("FOLDER_PATH", raising=False)
        monkeypatch.setenv("MULTIPLE_FILE_PATHS", "/a.json, /b.json, /c.json")

        result = get_input_files()
        assert result == [Path("/a.json"), Path("/b.json"), Path("/c.json")]


class TestConvertJsonToCsv:
    """Tests for convert_json_to_csv function."""

    def test_flat_object(self, tmp_path):
        """Should convert flat JSON object to CSV."""
        json_file = tmp_path / "flat.json"
        json_file.write_text('{"name": "Alice", "age": 30}')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "flat.csv"
        assert csv_file.exists()

        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 1
        assert rows[0]["name"] == "Alice"
        assert rows[0]["age"] == "30"

    def test_nested_object(self, tmp_path):
        """Should flatten nested JSON object."""
        json_file = tmp_path / "nested.json"
        json_file.write_text('{"user": {"name": "Bob", "address": {"city": "NYC"}}}')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "nested.csv"
        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 1
        assert rows[0]["user_name"] == "Bob"
        assert rows[0]["user_address_city"] == "NYC"

    def test_array_of_objects(self, tmp_path):
        """Should convert array of objects to multiple rows."""
        json_file = tmp_path / "array.json"
        json_file.write_text('[{"id": 1, "name": "A"}, {"id": 2, "name": "B"}]')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "array.csv"
        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 2
        assert rows[0]["id"] == "1"
        assert rows[1]["name"] == "B"

    def test_array_with_nested_objects(self, tmp_path):
        """Should flatten each object in array."""
        json_file = tmp_path / "nested_array.json"
        json_file.write_text('[{"user": {"name": "X"}}, {"user": {"name": "Y"}}]')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "nested_array.csv"
        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 2
        assert rows[0]["user_name"] == "X"
        assert rows[1]["user_name"] == "Y"

    def test_primitive_value(self, tmp_path):
        """Should handle primitive JSON values."""
        json_file = tmp_path / "primitive.json"
        json_file.write_text('"just a string"')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "primitive.csv"
        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 1
        assert rows[0]["value"] == "just a string"

    def test_array_of_primitives(self, tmp_path):
        """Should handle array of primitive values."""
        json_file = tmp_path / "primitives.json"
        json_file.write_text('[1, 2, 3]')

        convert_json_to_csv(json_file)

        csv_file = tmp_path / "primitives.csv"
        with open(csv_file) as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        assert len(rows) == 3
        assert [r["value"] for r in rows] == ["1", "2", "3"]
