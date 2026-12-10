#!/usr/bin/env python3
"""Build an exclusive batch manifest for open rows in a working grid."""
import argparse
import json
from pathlib import Path
import sys
import assemble_grid as a


def partition(path, eligible=None):
    rows = a.read_csv(path)
    if len(rows) < 2 or len(rows[0]) not in (1, 9) or rows[1] != ['row_id'] + a.COLUMNS:
        raise ValueError('Invalid working-grid title or header')
    if eligible is not None and (not isinstance(eligible, list) or any(not isinstance(x, str) or not x for x in eligible) or len(set(eligible)) != len(eligible)):
        raise ValueError('Eligible IDs must be a unique list of nonempty strings')
    seen, opened = set(), []
    for number, row in enumerate(rows[2:], 3):
        if not any(row):
            continue
        if len(row) != 10 or not row[0].strip() or not row[2].strip():
            raise ValueError(f'Invalid record {number}')
        if row[0] in seen:
            raise ValueError(f'Duplicate row_id: {row[0]}')
        seen.add(row[0])
        if row[1 + a.COLUMNS.index('Vérification nécessaire')].strip():
            opened.append(row[0])
    if eligible is not None:
        selected = set(eligible)
        if not selected.issubset(opened):
            raise ValueError('Eligible IDs must all identify open rows')
        opened = [rid for rid in opened if rid in selected]
    chunks = [opened[i:i + 4] for i in range(0, len(opened), 4)]
    return {'batches': [{'file': f'agent-{i + 1:04d}.csv', 'row_ids': chunk}
                        for i, chunk in enumerate(chunks)]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', required=True, type=Path)
    p.add_argument('--manifest', required=True, type=Path)
    p.add_argument('--eligible', type=Path, help='JSON array of open row IDs to research; omitted selects all')
    args = p.parse_args()
    try:
        eligible = json.loads(args.eligible.read_text(encoding='utf-8-sig')) if args.eligible else None
        result = partition(args.base, eligible)
        with args.manifest.open('x', encoding='utf-8', newline='\n') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
            f.write('\n')
    except (OSError, ValueError) as e:
        print(f'Partition failed: {e}', file=sys.stderr)
        return 1
    print(f"Batches: {len(result['batches'])}; rows: {sum(len(b['row_ids']) for b in result['batches'])}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
