# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "pytest"]
# ///
"""Unit tests for json2csv.py"""

import csv
from pathlib import Path

import pytest

from json2csv import convert_json_to_csv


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
