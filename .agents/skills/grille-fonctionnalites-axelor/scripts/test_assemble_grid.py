import csv
import json
import tempfile
import unittest
from pathlib import Path

import assemble_grid as a
import partition_grid as partition
import validate_grid as validate


class AssemblyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.base = self.root / 'base.csv'
        self.manifest = self.root / 'manifest.json'
        self.write(self.base, [['Grille'], ['row_id'] + a.COLUMNS,
                               ['a', 'CRM', 'Besoin, é', 'À CONFIRMER', 'Faible', 'Question ?', '', '', '', ''],
                               [], ['b', '', 'Autre', 'STANDARD', 'Élevé', '', '', '', '', '']])

    def write(self, path, rows):
        with path.open('w', encoding='utf-8', newline='') as f:
            csv.writer(f).writerows(rows)

    def batch(self, entries):
        self.manifest.write_text(json.dumps({'batches': entries}), encoding='utf-8')

    def test_patch_preserves_order_and_need(self):
        self.batch([{'file': 'one.csv', 'row_ids': ['a']}])
        self.write(self.root / 'one.csv', [a.RESPONSE, ['a', 'traite', 'STANDARD', 'Élevé', '', '', '', '', 'source, ligne 1', '']])
        rows, pending = a.assemble(self.base, self.manifest)
        self.assertEqual(pending, [])
        self.assertEqual(rows[2][:3], ['CRM', 'Besoin, é', 'STANDARD'])
        self.assertEqual(rows[2][8], 'source, ligne 1')
        self.assertEqual(rows[3], [])
        self.assertEqual(rows[4][1], 'Autre')
        out = self.root / 'out.csv'
        a.write_new(out, rows)
        self.assertEqual(a.read_csv(out), rows)
        with self.assertRaises(FileExistsError):
            a.write_new(out, rows)

    def test_missing_and_failure_keep_original(self):
        self.batch([{'file': 'one.csv', 'row_ids': ['a']}, {'file': 'missing.csv', 'row_ids': ['b']}])
        self.write(self.root / 'one.csv', [a.RESPONSE, ['a', 'echec_technique', '', '', '', '', '', '', '', 'timeout']])
        rows, pending = a.assemble(self.base, self.manifest)
        self.assertEqual(rows[2][2], 'À CONFIRMER')
        self.assertEqual(len(pending), 2)

    def test_duplicate_assignment_rejected(self):
        self.batch([{'file': 'one.csv', 'row_ids': ['a']}, {'file': 'two.csv', 'row_ids': ['a']}])
        with self.assertRaises(ValueError):
            a.assemble(self.base, self.manifest)

    def test_final_csv_validation(self):
        path = self.root / 'final.csv'
        self.write(path, [['Titre'], a.COLUMNS, ['CRM', 'Besoin', 'STANDARD', 'Élevé', 'source', '', '', '', ''], []])
        self.assertEqual(validate.validate(path), 1)
        self.write(path, [['Titre'], a.COLUMNS, ['CRM', 'Besoin', 'STANDARD']])
        with self.assertRaises(ValueError):
            validate.validate(path)

    def test_final_csv_rejects_partielle_and_wrong_header(self):
        path = self.root / 'final.csv'
        self.write(path, [['Titre'], a.COLUMNS, ['CRM', 'Besoin', 'Partielle', 'Faible', '', '', '', '', '']])
        with self.assertRaises(ValueError):
            validate.validate(path)
        self.write(path, [['Ligne source', 'Couverture'], ['1', 'STANDARD']])
        with self.assertRaises(ValueError):
            validate.validate(path)

    def test_final_csv_accepts_pair(self):
        path = self.root / 'final.csv'
        self.write(path, [['Titre'], a.COLUMNS, ['CRM', 'Besoin', 'STANDARD / SPECIFIQUE', 'Moyen', '', 'Vérifier la couverture.', '', '', '']])
        self.assertEqual(validate.validate(path), 1)

    def test_partition_covers_open_rows_once_in_groups_of_four(self):
        rows = [['Titre'], ['row_id'] + a.COLUMNS]
        rows += [[str(i), 'M' if i == 0 else '', 'Besoin', 'À CONFIRMER', 'Faible', 'Fait à vérifier', '', '', '', ''] for i in range(10)]
        rows += [['closed', 'M', 'Autre', 'STANDARD', 'Élevé', '', '', '', '', '']]
        self.write(self.base, rows)
        batches = partition.partition(self.base)['batches']
        self.assertEqual([len(x['row_ids']) for x in batches], [4, 4, 2])
        self.assertEqual([rid for b in batches for rid in b['row_ids']], [str(i) for i in range(10)])

    def test_partition_can_mix_sections(self):
        rows = [['Titre'], ['row_id'] + a.COLUMNS,
                ['a', 'CRM', 'A', 'À CONFIRMER', 'Faible', 'Fait', '', '', '', ''],
                ['b', '', 'B', 'À CONFIRMER', 'Faible', 'Fait', '', '', '', ''],
                ['c', 'Ventes', 'C', 'À CONFIRMER', 'Faible', 'Fait', '', '', '', '']]
        self.write(self.base, rows)
        batches = partition.partition(self.base)['batches']
        self.assertEqual([b['row_ids'] for b in batches], [['a', 'b', 'c']])

    def test_partition_selects_only_eligible_open_ids(self):
        rows = a.read_csv(self.base)
        rows[4][5] = 'Fait à vérifier'
        self.write(self.base, rows)
        self.assertEqual(partition.partition(self.base, ['b'])['batches'][0]['row_ids'], ['b'])
        with self.assertRaises(ValueError):
            partition.partition(self.base, ['unknown'])
        with self.assertRaises(ValueError):
            partition.partition(self.base, ['a', 'a'])

    def test_partition_rejects_duplicate_ids(self):
        rows = a.read_csv(self.base)
        rows.append(rows[2])
        self.write(self.base, rows)
        with self.assertRaises(ValueError):
            partition.partition(self.base)

    def test_agent_split_is_integrated_in_place(self):
        self.batch([{'file': 'split.csv', 'row_ids': ['a']}])
        parts = [['Besoin 1', 'STANDARD', 'Élevé', '', '', '', '', 'source'],
                 ['Besoin 2', 'SPECIFIQUE', 'Moyen', 'Vérifier la couverture.', '3', 'Adapter.', '', 'source']]
        self.write(self.root / 'split.csv', [a.RESPONSE, ['a', 'besoins_multiples', '', '', '', '', '', '', '', json.dumps(parts)]])
        rows, pending = a.assemble(self.base, self.manifest)
        self.assertEqual(pending, [])
        self.assertEqual(rows[2][:3], ['CRM', 'Besoin 1', 'STANDARD'])
        self.assertEqual(rows[3][:3], ['', 'Besoin 2', 'SPECIFIQUE'])
        self.assertEqual(rows[3][4], 'Vérifier la couverture.')
        self.assertEqual(rows[3][-1], 'source')
        self.assertEqual(rows[5][1], 'Autre')

    def test_split_rejects_malformed_parts(self):
        self.batch([{'file': 'split.csv', 'row_ids': ['a']}])
        self.write(self.root / 'split.csv', [a.RESPONSE, ['a', 'besoins_multiples', '', '', '', '', '', '', '', '[]']])
        with self.assertRaises(ValueError):
            a.assemble(self.base, self.manifest)

    def test_split_rejects_stale_response(self):
        rows = a.read_csv(self.base)
        rows[2:3] = [['a1', 'CRM', 'Besoin 1', 'À CONFIRMER', 'Faible', 'Fait 1', '', '', '', ''],
                     ['a2', '', 'Besoin 2', 'À CONFIRMER', 'Faible', 'Fait 2', '', '', '', '']]
        self.write(self.base, rows)
        self.batch([{'file': 'stale.csv', 'row_ids': ['a']}])
        self.write(self.root / 'stale.csv', [a.RESPONSE, ['a', 'traite', 'STANDARD', 'Élevé', '', '', '', '', '', '']])
        with self.assertRaises(ValueError):
            a.assemble(self.base, self.manifest)

    def test_resume_reuses_completed_response(self):
        self.batch([{'file': 'one.csv', 'row_ids': ['a']}, {'file': 'two.csv', 'row_ids': ['b']}])
        self.write(self.root / 'one.csv', [a.RESPONSE, ['a', 'traite', 'STANDARD', 'Élevé', '', '', '', '', 'source', '']])
        first, pending = a.assemble(self.base, self.manifest)
        self.assertEqual(len(pending), 1)
        self.assertEqual(first[2][2], 'STANDARD')
        self.write(self.root / 'two.csv', [a.RESPONSE, ['b', 'non_resolu', 'À CONFIRMER', 'Faible', 'Fait manquant', '', '', '', '', '']])
        final, pending = a.assemble(self.base, self.manifest)
        self.assertEqual(pending, [])
        self.assertEqual(final[2][2], 'STANDARD')
        self.assertEqual(final[4][2], 'À CONFIRMER')

    def test_unknown_response_rejected(self):
        self.batch([{'file': 'one.csv', 'row_ids': ['a']}])
        self.write(self.root / 'one.csv', [a.RESPONSE, ['b', 'traite', 'STANDARD', 'Élevé', '', '', '', '', '', '']])
        with self.assertRaises(ValueError):
            a.assemble(self.base, self.manifest)


if __name__ == '__main__':
    unittest.main()
