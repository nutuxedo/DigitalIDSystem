# test for sheets.py
# pytest assert
import json

import pytest

from backend.sheets import (
    _find_columns,
    _load_spreadsheet_id,
    _normalize_column_name,
)


def test_student_id():
    actual = _normalize_column_name("Student_ID")
    expected = "student id"
    assert actual == expected


def test_name():
    actual = _normalize_column_name("            Name")
    expected = "name"
    assert actual == expected


def test_first_name():
    actual = _normalize_column_name("FIRST   NAMe")
    expected = "first name"
    assert actual == expected


def test_find_columns():
    headers = [
        "id",
        "surname",
        "given name",
        "position",
        "sub-role",
        "headshot",
        "band",
        "approval status",
        "date and time",
        "email add",
    ]
    actual = _find_columns(headers)
    expected = {
        "id": "id",
        "lastname": "surname",
        "firstname": "given name",
        "role": "position",
        "subrole": "sub-role",
        "headshot": "headshot",
        "bandname": "band",
        "status": "approval status",
        "timestamp": "date and time",
        "email": "email add",
    }
    assert actual == expected


def test_load_spreadsheet_id_from_config(tmp_path):
    config_file = tmp_path / "sheets_config.json"
    config_file.write_text(
        json.dumps({"spreadsheet_id": "  example-id  "}),
        encoding="utf-8",
    )

    assert _load_spreadsheet_id(config_file) == "example-id"


def test_load_spreadsheet_id_requires_config(tmp_path):
    config_file = tmp_path / "missing.json"

    with pytest.raises(RuntimeError, match="config file not found"):
        _load_spreadsheet_id(config_file)


def test_load_spreadsheet_id_rejects_missing_value(tmp_path):
    config_file = tmp_path / "sheets_config.json"
    config_file.write_text("{}", encoding="utf-8")

    with pytest.raises(RuntimeError, match="non-empty 'spreadsheet_id'"):
        _load_spreadsheet_id(config_file)
