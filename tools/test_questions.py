"""Pemeriksaan isi bank SKD dengan pustaka standar Python."""
import hashlib
import importlib.util
import itertools
import json
import re
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1] / 'skd-cpns-soal-pembahasan'
SPEC = importlib.util.spec_from_file_location('build_questions', Path(__file__).with_name('build_questions.py'))
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)
LOCAL = build.load('data/soal-lokal-250.json')
BY_ID = {x['id']: x for x in LOCAL}


def answer(number):
    x = BY_ID[f'TIU-{number:02}']
    return x['options'][x['answer']]


def rotate(mask):
    return sorted((p % 3)*3 + 2-p//3 for p in mask)


def reflect(mask):
    return sorted(p//3*3 + 2-p % 3 for p in mask)


def shift(mask):
    return sorted(p//3*3 + (p % 3+1) % 3 for p in mask)


class QuestionsTest(unittest.TestCase):
    def test_options_render_as_markdown_list(self):
        rendered = build.options(LOCAL[0])
        self.assertEqual(rendered.splitlines(), [
            f'- {letter}. {LOCAL[0]["options"][letter]}' for letter in 'ABCDE'
        ])

    def test_local_schema_and_coverage(self):
        build.validate(LOCAL)
        self.assertEqual(Counter(x['category'] for x in LOCAL), {'TWK': 50, 'TIU': 150, 'TKP': 50})
        self.assertEqual(len({x['question'] for x in LOCAL}), 250)
        expected = {'Silogisme', 'Penalaran induktif', 'Analitis', 'Berhitung', 'Deret angka', 'Perbandingan kuantitatif', 'Soal cerita', 'Serial', 'Analogi', 'Penalaran matriks'}
        self.assertEqual({x['competency'] for x in LOCAL if x['category'] == 'TIU'}, expected)
        for cat in ['TWK', 'TIU', 'TKP']:
            ids = [int(x['id'].split('-')[-1]) for x in LOCAL if x['category'] == cat]
            self.assertEqual(ids, list(range(1, len(ids)+1)))
        for x in LOCAL:
            if x['category'] == 'TKP':
                self.assertEqual(set(x['reasons']), set('ABCDE'))
                self.assertTrue(all(x['reasons'].values()))

    def test_arithmetic_answers(self):
        expected = [16, '7/12', '2/3', 144, 32, 45, 7, 7, '3/8', '0,42', 36, 42, 24, 12, 465]
        for n, value in enumerate(expected, 56):
            with self.subTest(id=n):
                self.assertEqual(answer(n), str(value))
        self.assertEqual(Fraction(5, 6)-Fraction(1, 4), Fraction(answer(57)))
        self.assertEqual(Fraction(3, 5)/Fraction(9, 10), Fraction(answer(58)))

    def test_number_sequences(self):
        expected = [33, 36, 324, 10, 42, 48, 216, 161, 283, 13, 50, 65, 54, 42, 23]
        for n, value in enumerate(expected, 71):
            with self.subTest(id=n):
                self.assertEqual(answer(n), str(value))

    def test_word_problem_answers(self):
        expected = [306000, 300000, 60, 60, 10, 8, 9, 78, 76, 20, 63, 15, 90000, '3/28', 14]
        for n, value in enumerate(expected, 96):
            with self.subTest(id=n):
                self.assertEqual(answer(n), str(value))
        self.assertEqual(Fraction(3, 8)*Fraction(2, 7), Fraction(answer(109)))
        self.assertEqual(Fraction(1)/(Fraction(1, 6)-Fraction(1, 18)), int(answer(102)))

    def test_analytical_constraints(self):
        valid = [p for p in itertools.permutations('ABCDE')
                 if p[0] == 'E' and p[-1] == 'D'
                 and p.index('B') == p.index('A')+1 and p.index('C') == p.index('B')+1]
        self.assertEqual({p[2] for p in valid}, {answer(46)})
        valid = [p for p in itertools.permutations('ABCDEF')
                 if p[0] == 'A' and p[-1] == 'F' and p.index('C') == p.index('B')+1]
        self.assertTrue(valid)
        self.assertTrue(all(p[4] != 'B' for p in valid))
        self.assertEqual(answer(50), 'B bukan urutan kelima')
        schedules = [p for p in itertools.permutations(['Ari', 'Bela', 'Citra'])
                     if p[1] == 'Bela' and p.index('Ari') < p.index('Citra')]
        self.assertEqual(schedules, [('Ari', 'Bela', 'Citra')])
        self.assertEqual(answer(48), 'Senin')

    def test_quantitative_comparisons(self):
        expected = ['P > Q', 'P > Q', 'P dapat lebih besar maupun lebih kecil daripada Q', 'P > Q', 'P < Q', 'P = Q',
                    'P ≤ Q; P < Q dan P = Q keduanya mungkin', 'P < Q', 'P = Q', 'P dapat lebih besar maupun lebih kecil daripada Q']
        self.assertEqual([answer(n) for n in range(86, 96)], expected)
        # Contoh tandingan bagi ketidakpastian dan batas maksimum produk.
        self.assertEqual({(x > 0)-(x < 0) for x in [-7, 7]}, {-1, 1})
        self.assertEqual(max(m*(10-m) for m in range(1, 10)), 25)

    def test_all_figural_keys_and_ambiguity_regression(self):
        figures = [x for x in LOCAL if 'figure' in x]
        self.assertEqual(len(figures), 40)
        transforms = {'rotasi 90° searah jarum jam': rotate, 'pencerminan kiri–kanan': reflect,
                      'pergeseran satu kolom ke kanan dengan kembali ke kiri pada baris yang sama': shift,
                      'pertukaran sel bertitik dan kosong': lambda m: [p for p in range(9) if p not in m]}
        operations = {'gabungan': lambda a, b: sorted(set(a)|set(b)),
                      'irisan': lambda a, b: sorted(set(a)&set(b)),
                      'XOR': lambda a, b: sorted(set(a)^set(b)),
                      'selisih kiri dikurangi tengah': lambda a, b: sorted(set(a)-set(b))}
        signatures = set()
        for x in figures:
            f = x['figure']; p = f['panels']; rule = f['rule']
            with self.subTest(id=x['id']):
                ET.parse(ROOT/f['path'])
                signature = json.dumps((f['layout'], p))
                self.assertNotIn(signature, signatures); signatures.add(signature)
                if f['layout'] == 'analogy':
                    compatible = [fn for fn in transforms.values() if fn(p[0]) == p[1]]
                    self.assertEqual(len(compatible), 1, 'Pasangan awal mendukung beberapa transformasi')
                    expected = compatible[0](p[2])
                elif f['layout'] == 'matrix':
                    op = operations[rule]
                    for start in [0, 3]:
                        self.assertEqual(op(p[start], p[start+1]), p[start+2])
                    expected = op(p[6], p[7])
                elif rule in ['rotate', 'shift']:
                    fn = rotate if rule == 'rotate' else shift
                    for i in range(3):
                        self.assertEqual(fn(p[i]), p[i+1])
                    expected = fn(p[3])
                elif 'growth_order' in rule:
                    order = rule['growth_order']
                    for i in range(4):
                        self.assertEqual(sorted(order[:i+1]), p[i])
                    expected = sorted(order[:5])
                else:
                    order = rule['deletion_order']
                    for i in range(4):
                        self.assertEqual(sorted(order[i:]), p[i])
                    expected = sorted(order[4:])
                self.assertEqual(f['choices']['ABCDE'.index(x['answer'])], expected)
                self.assertEqual(sum(v == expected for v in f['choices']), 1)

    def test_curated_option_mapping_and_source_identity(self):
        raw = {}
        for p in (ROOT/'bank-soal-internet/sumber').glob('paket-*.json'):
            raw.update({x['id']: x for x in json.loads(p.read_text())})
        curated = build.load('bank-soal-internet/sumber/soal-terkurasi-500.json')
        self.assertEqual(len(curated), 500)
        self.assertEqual(Counter(x['category'] for x in curated), {'TWK': 148, 'TIU': 127, 'TKP': 225})
        for x in curated:
            source = raw[x['source_id']]
            self.assertEqual(source['kat'], x['category'])
            self.assertEqual(source['sub'], x['source_subtopic'])
            for before, after in x['option_mapping'].items():
                self.assertEqual(source['o'][before], x['options'][after])
            if x['category'] != 'TKP':
                self.assertEqual(x['answer'], x['option_mapping'][source['k']])
            elif x['source_id'] != 'P1-TKP-02':
                for before, after in x['option_mapping'].items():
                    self.assertEqual(source['s'][before], x['scores'][after])
            self.assertTrue(x['question_file'].startswith(x['category'].lower()+'/'))
        x = next(x for x in curated if x['id'] == 'NET-TWK-004')
        self.assertIn('E merendahkan', x['explanation'])
        self.assertIn('merendahkan', x['options']['E'])

    def test_source_hashes_and_license(self):
        manifest = build.load('tryout-jalurasn/manifest.json')
        self.assertEqual(len(manifest['source_files']), 10)
        total = 0; ids = []
        for info in manifest['source_files']:
            content = (ROOT/info['local_file']).read_bytes()
            self.assertEqual(hashlib.sha256(content).hexdigest(), info['sha256'])
            items = json.loads(content); total += len(items); ids += [x['id'] for x in items]
            self.assertEqual(Counter(x['kat'] for x in items), {'TWK': 30, 'TIU': 35, 'TKP': 45})
            q = (ROOT/f'tryout-jalurasn/{info["package"]:02}-soal.md').read_text()
            a = (ROOT/f'tryout-jalurasn/{info["package"]:02}-pembahasan.md').read_text()
            for x in items:
                self.assertIn(x['q'], q); self.assertIn(x['p'], a)
                for c in 'ABCDE': self.assertIn(f'{c}. {x["o"][c]}', q)
        self.assertEqual(total, 1100); self.assertEqual(len(set(ids)), total)
        license_text = (ROOT/'tryout-jalurasn/LICENSE-JalurASN.txt').read_text()
        self.assertIn('Copyright (c) 2026 Roki Fauzi', license_text)
        self.assertEqual(license_text, (ROOT/'bank-soal-internet/sumber/LICENSE-JalurASN.txt').read_text())

    def test_markdown_links_and_category_introductions(self):
        for path in ROOT.rglob('*.md'):
            if any(part.startswith('.') for part in path.relative_to(ROOT).parts):
                continue
            text = path.read_text()
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if '://' in target or target.startswith('#'):
                    continue
                filename, _, anchor = target.partition('#')
                resolved = (path.parent/unquote(filename)).resolve()
                self.assertTrue(resolved.exists(), f'{path}: {target}')
                if anchor and resolved.suffix == '.md' and re.fullmatch(r'(net-)?(twk|tiu|tkp)-\d+|p\d+-(twk|tiu|tkp)-\d+', anchor):
                    self.assertRegex(resolved.read_text().lower(), r'(?m)^#{2,3} '+re.escape(anchor)+r'(?:\s|$)')
            if path.name.endswith('pembahasan.md') and path.parent.name in ['twk', 'tiu']:
                self.assertNotIn('Bobot TKP', text)

    def test_document_counts(self):
        for cat, (qf, af) in build.FILES.items():
            for filename in [qf, af]:
                ids = re.findall(r'^## ('+cat+r'-\d+)\b', (ROOT/filename).read_text(), re.M)
                self.assertEqual(ids, [x['id'] for x in LOCAL if x['category'] == cat])
        self.assertEqual(len(list((ROOT/'assets/tiu').glob('*.svg'))), 40)


if __name__ == '__main__':
    unittest.main()
