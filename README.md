# CSV Merger

A tiny solo CLI to merge multiple CSV files by header, with optional key-based join and simple validations. Built as a weekend utility.

Usage
- Merge: `python -m src out.csv in1.csv in2.csv`
- Exits non-zero on header mismatch; tolerates different column order if names match.
