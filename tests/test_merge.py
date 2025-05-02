from pathlib import Path
from src.csv_merger import merge_by_header


def test_merge_simple(tmp_path: Path):
    a = tmp_path / "a.csv"
    b = tmp_path / "b.csv"
    a.write_text("id,name\n1,Ann\n", encoding="utf-8")
    b.write_text("id,name\n2,Bob\n", encoding="utf-8")
    rows = merge_by_header([a, b])
    assert rows[0] == ["id", "name"]
    assert rows[1:] == [["1", "Ann"], ["2", "Bob"]]

