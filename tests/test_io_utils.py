"""tests/test_io_utils.py - Tests for CSV input and output functions.

WHY: Professional Python projects include tests to verify that reusable
     functions work correctly and to catch problems early when changes
     are made.

OBS: You do not need to read or modify this file.
"""

# === DECLARE IMPORTS (BRING IN FREE CODE) ===

from pathlib import Path

from streaming.core.io_utils import append_csv_row, read_csv_rows

# === TEST WRITING AND READING ===


def test_append_then_read(tmp_path: Path) -> None:
    """Confirm appended rows can be read back, with one header."""
    path = tmp_path / "output" / "rows.csv"
    append_csv_row(path, {"id": "1", "note": "first"}, ["id", "note"])
    append_csv_row(path, {"id": "2", "note": "second"}, ["id", "note"])

    assert read_csv_rows(path) == [
        {"id": "1", "note": "first"},
        {"id": "2", "note": "second"},
    ]
