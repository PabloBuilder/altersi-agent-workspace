#!/usr/bin/env python3
"""Validate the mechanical format of a delivered feature-grid CSV."""
import argparse
import csv
import sys
from pathlib import Path
import assemble_grid as a


def validate(path):
    rows = a.read_csv(path)
    if len(rows) < 2 or len(rows[0]) not in (1, 9) or rows[1] != a.COLUMNS:
        raise ValueError('Invalid title or nine-column header')
    count = 0
    for number, row in enumerate(rows[2:], 3):
        if not any(row):
            continue
        if len(row) != 9 or not row[1].strip() or not row[2].strip():
            raise ValueError(f'Invalid record {number}')
        verdict = row[2].strip()
        categories = {'STANDARD', 'PARAMETRAGE', 'SPECIFIQUE'}
        parts = verdict.split(' / ')
        if verdict != 'À CONFIRMER' and not (len(parts) in (1, 2) and all(p in categories for p in parts) and len(set(parts)) == len(parts)):
            raise ValueError(f'Invalid availability at record {number}: {verdict}')
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    args = parser.parse_args()
    try:
        count = validate(args.csv)
    except (OSError, ValueError, csv.Error) as e:
        print(f'Invalid CSV: {e}', file=sys.stderr)
        return 1
    print(f'CSV valid: {count} requirement records')
    return 0


if __name__ == '__main__':
    sys.exit(main())
