#!/usr/bin/env python3
"""Assemble a working grid and agent responses; never overwrite the output."""
import argparse
import csv
import json
import os
import sys
import tempfile
from pathlib import Path

COLUMNS = ['Partie du besoin', 'Besoin client', 'Couverture Axelor', 'Niveau de confiance', 'Vérification nécessaire', 'Complexité sur 10', 'Travail spécifique à prévoir', 'Remarques', 'Sources']
RESPONSE = ['row_id', 'status'] + COLUMNS[2:] + ['signalement']
STATUSES = {'traite', 'non_resolu', 'echec_technique', 'besoins_multiples'}


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f, strict=True))


def assemble(base, manifest_path):
    rows = read_csv(base)
    headers = [['row_id'] + COLUMNS]
    indexes = [i for i, row in enumerate(rows) if row in headers]
    if len(indexes) != 1:
        raise ValueError('Expected exactly one working-grid header')
    header = indexes[0]
    if header != 1 or len(rows[0]) not in (1, 9):
        raise ValueError('Expected one title record before the working-grid header')
    ids = {}
    for i, row in enumerate(rows[header + 1:], header + 1):
        if not any(row):
            continue
        if len(row) != 10 or not row[0].strip() or not row[2].strip():
            raise ValueError(f'Invalid working-grid record {i + 1}')
        if row[0] in ids:
            raise ValueError(f'Duplicate row_id: {row[0]}')
        ids[row[0]] = i
    manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
    if not isinstance(manifest, dict) or set(manifest) != {'batches'} or not isinstance(manifest['batches'], list):
        raise ValueError('Manifest must contain a batches list')
    assigned, received, pending = set(), set(), []
    updates, splits = {}, {}
    for batch in manifest['batches']:
        if not isinstance(batch, dict) or set(batch) != {'file', 'row_ids'} or not isinstance(batch['file'], str) or not isinstance(batch['row_ids'], list):
            raise ValueError('Each batch requires file and row_ids')
        expected = batch['row_ids']
        if not 1 <= len(expected) <= 4 or any(not isinstance(x, str) or x not in ids for x in expected):
            raise ValueError('Each batch must contain 1–4 known row IDs')
        if len(set(expected)) != len(expected) or assigned.intersection(expected):
            raise ValueError('Duplicate assignment')
        assigned.update(expected)
        path = manifest_path.parent / batch['file']
        if not path.exists():
            pending.extend(f'{x}: fichier absent' for x in expected)
            continue
        records = read_csv(path)
        if not records or records[0] != RESPONSE:
            raise ValueError(f'Invalid response header: {path}')
        for row in records[1:]:
            if len(row) != len(RESPONSE):
                raise ValueError(f'Invalid response record: {path}')
            rid, status = row[:2]
            if rid not in expected or rid in received:
                raise ValueError(f'Unexpected or duplicate response: {rid}')
            if status not in STATUSES:
                raise ValueError(f'Invalid status for {rid}: {status}')
            received.add(rid)
            if status == 'echec_technique':
                if not row[-1].strip():
                    raise ValueError(f'Missing signalement for {rid}')
                pending.append(f'{rid}: {status}: {row[-1]}')
            elif status == 'besoins_multiples':
                try:
                    parts = json.loads(row[-1])
                except (ValueError, TypeError) as exc:
                    raise ValueError(f'Invalid split JSON for {rid}') from exc
                if not isinstance(parts, list) or len(parts) < 2:
                    raise ValueError(f'Split must contain at least two rows: {rid}')
                for part in parts:
                    if not isinstance(part, list) or len(part) != 8 or any(not isinstance(x, str) for x in part) or not all(part[i].strip() for i in (0, 1, 2)):
                        raise ValueError(f'Invalid split row for {rid}')
                splits[rid] = parts
            else:
                if status == 'non_resolu' and (row[2] != 'À CONFIRMER' or not row[RESPONSE.index('Vérification nécessaire')].strip()):
                    raise ValueError(f'Invalid unresolved response: {rid}')
                if not row[2].strip() or not row[3].strip():
                    raise ValueError(f'Missing verdict or confidence: {rid}')
                updates[rid] = row[2:-1]
        pending.extend(f'{x}: réponse absente' for x in expected if x not in received)
    for rid, values in updates.items():
        rows[ids[rid]][3:] = values
    output = rows[:header] + [COLUMNS]
    for row in rows[header + 1:]:
        if any(row) and row[0] in splits:
            for i, part in enumerate(splits[row[0]]):
                output.append([row[1] if i == 0 else ''] + part)
        else:
            output.append(row[1:] if any(row) else [])
    return output, pending


def write_new(path, rows):
    # Write a complete temporary file before publishing; hard-link creation is exclusive.
    fd, temp = tempfile.mkstemp(prefix='.grid-', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerows(rows)
        os.link(temp, path)
    finally:
        os.unlink(temp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', required=True, type=Path)
    parser.add_argument('--manifest', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    try:
        rows, pending = assemble(args.base, args.manifest)
        write_new(args.output, rows)
    except (OSError, ValueError, csv.Error, json.JSONDecodeError) as exc:
        print(f'Assembly failed: {exc}', file=sys.stderr)
        return 1
    for item in pending:
        print(item, file=sys.stderr)
    print(f'CSV created: {args.output}; pending: {len(pending)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
