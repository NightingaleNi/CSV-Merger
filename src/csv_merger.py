#!/usr/bin/env python3
import csv
import sys
from pathlib import Path
from typing import List, Optional


def merge_by_header(files: List[Path]) -> List[List[str]]:
    if not files:
        return []
    rows = []
    header = None
    for f in files:
        with f.open(newline='', encoding='utf-8') as fh:
            reader = csv.reader(fh)
            try:
                h = next(reader)
            except StopIteration:
                continue
            if header is None:
                header = h
                rows.append(h)
            elif h != header:
                # allow different column order by normalizing if same set
                if set(h) == set(header):
                    index = [h.index(col) for col in header]
                    rows.extend([ [row[i] if i < len(row) else '' for i in index] for row in reader ])
                    continue
                raise ValueError(f"Header mismatch in {f}")
            rows.extend(list(reader))
    return rows


def main(argv: List[str]) -> int:
    if len(argv) < 3:
        print("Usage: csv-merger output.csv input1.csv [input2.csv ...]", file=sys.stderr)
        return 2
    out = Path(argv[1])
    files = [Path(p) for p in argv[2:]]
    try:
        merged = merge_by_header(files)
    except Exception as e:
        print(str(e), file=sys.stderr)
        return 1
    with out.open('w', newline='', encoding='utf-8') as fh:
        writer = csv.writer(fh)
        writer.writerows(merged)
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
