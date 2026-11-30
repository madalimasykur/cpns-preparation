#!/usr/bin/env python3
"""Bangun Markdown/SVG dari JSON. --check memeriksa sinkronisasi tanpa menulis."""
import argparse
import hashlib
import html
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skd-cpns-soal-pembahasan'
LETTERS = 'ABCDE'
FILES = {'TWK': ('01-soal-twk.md', '02-pembahasan-twk.md'),
         'TIU': ('03-soal-tiu.md', '04-pembahasan-tiu.md'),
         'TKP': ('05-soal-tkp.md', '06-pembahasan-tkp.md')}
COMMIT = '73b0d96e392402030b158bb1200ce1fc87c7c194'
UPSTREAM = f'https://github.com/RokiFauziErenJaegar/jalurasn/blob/{COMMIT}'


def load(name):
    return json.loads((ROOT / name).read_text())


def options(x):
    return '\n'.join(f'- {c}. {x["options"][c]}' for c in LETTERS)


def positions(p):
    return '?' if p is None else (', '.join(str(v+1) for v in p) or 'kosong')


def svg(item):
    fig = item['figure']; matrix = fig['layout'] == 'matrix'
    height = 650 if matrix else 350
    glyph = fig['glyph']
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" viewBox="0 0 800 {height}" role="img" aria-labelledby="title desc">',
             f'<title id="title">{item["id"]}: {item["subtopic"]}</title>',
             f'<desc id="desc">Kisi 3 kali 3 dengan simbol {html.escape(glyph)}. Pola soal di atas dan pilihan A sampai E di bawah; transkripsi ada pada halaman soal.</desc>',
             '<rect width="800" height="100%" fill="white"/>', '<g font-family="sans-serif" fill="#172033">']

    def draw_glyph(cx, cy):
        r = 10
        hollow = glyph.startswith('outline-')
        name = glyph.removeprefix('outline-')
        fill = 'white' if hollow else '#172033'
        stroke = '#172033'
        if name == 'circle':
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        elif name in {'square', 'triangle', 'diamond', 'pentagon', 'hexagon', 'octagon', 'star'}:
            sides = {'square': 4, 'triangle': 3, 'diamond': 4, 'pentagon': 5,
                     'hexagon': 6, 'octagon': 8, 'star': 8}[name]
            points = []
            if name == 'diamond':
                angles = [-90, 0, 90, 180]
                radii = [r * 1.25] * 4
            elif name == 'star':
                angles = [-90 + i * 45 for i in range(8)]
                radii = [r if i % 2 == 0 else r * .45 for i in range(8)]
            else:
                offset = -90 if name in {'triangle', 'pentagon', 'hexagon', 'octagon'} else -45
                angles = [offset + i * 360 / sides for i in range(sides)]
                radii = [r] * sides
            for angle, radius in zip(angles, radii):
                px = cx + radius * math.cos(math.radians(angle))
                py = cy + radius * math.sin(math.radians(angle))
                points.append(f'{px:.1f},{py:.1f}')
            parts.append(f'<polygon points="{" ".join(points)}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        elif name in {'plus', 'cross', 'arrow', 'chevron'}:
            paths = {
                'plus': f'M{cx} {cy-r} V{cy+r} M{cx-r} {cy} H{cx+r}',
                'cross': f'M{cx-r*.7} {cy-r*.7} L{cx+r*.7} {cy+r*.7} M{cx+r*.7} {cy-r*.7} L{cx-r*.7} {cy+r*.7}',
                'arrow': f'M{cx} {cy+r} V{cy-r*.4} M{cx-r*.65} {cy-r*.4} L{cx} {cy-r} L{cx+r*.65} {cy-r*.4}',
                'chevron': f'M{cx-r*.6} {cy-r*.5} L{cx+r*.3} {cy} L{cx-r*.6} {cy+r*.5} M{cx} {cy-r*.5} L{cx+r*.9} {cy} L{cx} {cy+r*.5}',
            }
            parts.append(f'<path d="{paths[name]}" fill="none" stroke="{stroke}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')

    def tile(mask, x, y, label):
        parts.append(f'<text x="{x+45}" y="{y-10}" text-anchor="middle" font-size="16">{html.escape(label)}</text>')
        parts.append(f'<rect x="{x}" y="{y}" width="90" height="90" fill="#fafafa" stroke="#526075" stroke-width="2"/>')
        for k in [1, 2]:
            parts.append(f'<path d="M{x+30*k},{y}v90 M{x},{y+30*k}h90" stroke="#c7cdd6" fill="none"/>')
        if mask is None:
            parts.append(f'<text x="{x+45}" y="{y+61}" text-anchor="middle" font-size="45">?</text>')
        else:
            for p in mask:
                draw_glyph(x+15+30*(p%3), y+15+30*(p//3))
    for i, mask in enumerate(fig['panels']):
        x, y = (210+(i%3)*140, 40+(i//3)*135) if matrix else (45+i*150, 45)
        tile(mask, x, y, f'{i//3+1},{i%3+1}' if matrix else str(i+1))
    if fig['layout'] == 'analogy':
        for x, symbol in [(170, ':'), (320, '='), (470, ':')]:
            parts.append(f'<text x="{x}" y="100" font-size="28">{symbol}</text>')
    opt_y = 515 if matrix else 230
    parts.append(f'<text x="30" y="{opt_y-35}" font-size="17">Pilihan jawaban</text>')
    for i, mask in enumerate(fig['choices']):
        tile(mask, 45+150*i, opt_y, LETTERS[i])
    return '\n'.join(parts+['</g>', '</svg>', ''])


def transcript(x):
    f = x['figure']
    glyph = f['glyph'].replace('outline-', 'outline ')
    lines = ['<details>', '<summary>Transkripsi gambar (akses teks)</summary>', '',
             f'Setiap simbol pada soal ini berbentuk {glyph}. Sel 1–9 dibaca per baris dari kiri atas; angka menunjukkan sel yang berisi simbol tersebut.', '']
    for i, p in enumerate(f['panels']):
        label = f'baris {i//3+1}, kolom {i%3+1}' if f['layout'] == 'matrix' else f'gambar {i+1}'
        lines.append(f'- {label}: {positions(p)}')
    lines += [f'- Opsi {c}: {positions(p)}' for c, p in zip(LETTERS, f['choices'])]
    return '\n'.join(lines+['', '</details>'])


def validate(items):
    assert len({x['id'] for x in items}) == len(items), 'ID duplikat'
    for x in items:
        assert x['category'] in FILES, x['id']
        assert set(x['options']) == set(LETTERS), x['id']
        assert len(set(x['options'].values())) == 5, x['id']
        assert x['answer'] in LETTERS and x['question'].strip(), x['id']
        if x['category'] == 'TKP':
            assert set(x['weights']) == set(LETTERS), x['id']
            assert sorted(x['weights'].values()) == [1, 2, 3, 4, 5], x['id']
            assert x['weights'][x['answer']] == 5, x['id']
        else:
            assert x['explanation'].strip(), x['id']
        if 'figure' in x:
            f = x['figure']
            assert f.get('glyph') in {'circle', 'square', 'triangle', 'diamond', 'pentagon', 'hexagon', 'octagon', 'star', 'plus', 'cross', 'arrow', 'chevron', 'outline-square', 'outline-triangle', 'outline-hexagon'}, x['id']
            assert len(f['choices']) == 5 and len({tuple(c) for c in f['choices']}) == 5, x['id']
            for p in f['panels'] + f['choices']:
                assert p is None or (len(p) == len(set(p)) and all(0 <= n < 9 for n in p)), x['id']


def key_lines(items):
    lines = ['## Kunci ringkas', '']
    for start in range(0, len(items), 10):
        lines += [' · '.join(f'{x["id"]}: {x["answer"]}' for x in items[start:start+10]), '']
    return lines


def render_local(items, out):
    for cat, (qf, af) in FILES.items():
        group = [x for x in items if x['category'] == cat]
        q = [f'# {cat} — {len(group)} soal latihan', '',
             'Soal susunan lokal berdasarkan rujukan konsep, bukan soal resmi atau prediksi. Pilih satu jawaban paling tepat.', '',
             '[Petunjuk](README.md) · [Sumber dan cakupan](SUMBER-DAN-CAKUPAN.md)', '']
        a = [f'# {cat} — kunci dan pembahasan', '', f'[Halaman soal]({qf}) · [Petunjuk](README.md)', '',
             'Bobot 1–5 adalah penilaian editorial, bukan bobot resmi BKN. Bobot tengah bergantung pada konteks; kosong 0.' if cat == 'TKP' else 'Satu jawaban benar per soal; benar 5, salah/kosong 0.', ''] + key_lines(group)
        for x in group:
            id = x['id']; meta = f'**Kompetensi:** {x["competency"]}. **Fokus:** {x["subtopic"]}.'
            q += [f'## {id}', '', meta, '', x['question'], '']
            if 'figure' in x:
                q += [f'![Pola dan pilihan gambar {id}]({x["figure"]["path"]})', '', transcript(x), '']
                out[x['figure']['path']] = svg(x)
            q += [options(x), '']
            label = 'pilihan terbaik ' if cat == 'TKP' else ''
            a += [f'## {id} — {label}{x["answer"]}', '', meta, '']
            if cat == 'TKP':
                a += ['| Opsi | Bobot latihan | Alasan |', '|---|---:|---|'] + [f'| {c} | {x["weights"][c]} | {x["reasons"][c]} |' for c in LETTERS] + ['']
            else:
                a += [x['explanation'], '']
            refs = ' · '.join(f'[{label}]({r})' for label, r in zip(['Materi konsep', 'Rujukan daring'], x['references']))
            a += [refs+f' · [Kembali ke soal]({qf}#{id.lower()})', '']
        out[qf] = '\n'.join(q + [f'[Buka pembahasan setelah selesai]({af})', ''])
        out[af] = '\n'.join(a)


def render_curated(items, out):
    groups = defaultdict(list)
    for x in items:
        groups[x['question_file']].append(x)
    for qf, group in groups.items():
        cat = group[0]['category']; num = Path(qf).name[:2]; af = group[0]['answer_file']
        q = [f'# {cat} — paket internet {num}', '', f'{len(group)} soal JalurASN (MIT), ditinjau dan dikelompokkan secara editorial. ID sumber dan urutan opsi lokal tetap dipertahankan.', '', '[Daftar kategori](README.md) · [Catatan kurasi](../CATATAN-KURASI.md)', '']
        a = [f'# {cat} — pembahasan paket internet {num}', '', f'[Soal]({Path(qf).name}) · [Daftar kategori](README.md)', '',
             'Bobot TKP adalah penilaian latihan pihak ketiga/editorial, bukan bobot resmi BKN.' if cat == 'TKP' else 'Satu jawaban benar; benar 5, salah/kosong 0. Pembahasan mengacu pada opsi lokal yang ditampilkan.', ''] + key_lines(group)
        for x in group:
            meta = f'**Materi:** {x["subtopic"]}. **Submateri sumber:** {x.get("source_subtopic", x["subtopic"])}. **ID sumber:** {x["source_id"]}.'
            url = f'[Sumber daring]({x["source_url"]})'
            q += [f'## {x["id"]}', '', meta, '', x['question'], '', options(x), '', url, '']
            label = 'pilihan terbaik ' if cat == 'TKP' else ''
            a += [f'## {x["id"]} — {label}{x["answer"]}', '', meta, '']
            if cat == 'TKP':
                a += ['| Opsi | Bobot latihan |', '|---|---:|']+[f'| {c} | {x["weights"][c]} |' for c in LETTERS]+['']
            a += [x['explanation'], '', url+f' · [Kembali ke soal]({Path(qf).name}#{x["id"].lower()})', '']
        out['bank-soal-internet/'+qf] = '\n'.join(q)
        out['bank-soal-internet/'+af] = '\n'.join(a)


def render_tryouts(out):
    manifest = load('tryout-jalurasn/manifest.json')
    curated = {x['source_id']: x for x in load('bank-soal-internet/sumber/soal-terkurasi-500.json')}
    excluded = {x['id']: x['reason'] for x in load('bank-soal-internet/sumber/manifest.json')['excluded']}
    changed = set(load('data/audit-penempatan.json')['changed_ids'])
    old_edits = set(load('bank-soal-internet/sumber/manifest.json')['editorially_changed_ids'])
    index = ['# Seluruh paket tryout JalurASN', '',
             '**10 paket × 110 = 1.100 entri sumber**, dengan opsi, ID, kunci/bobot, dan pembahasan asli. Copyright (c) 2026 Roki Fauzi; [lisensi MIT utuh](LICENSE-JalurASN.txt).', '',
             f'[Repositori pada commit arsip]({UPSTREAM}) · [Manifest dan hash](manifest.json) · [Indeks latihan](../README.md)', '',
             'Paket ini adalah salinan lengkap, bukan hasil kurasi. Soal yang ambigu tetap disertakan dan diberi catatan bila sudah teridentifikasi. Paket 06–10 baru diarsipkan; isi setiap butir belum divalidasi substantif seluruhnya. Pembahasan asli tidak selalu membahas setiap pengecoh.', '',
             'Setiap paket berisi 30 TWK, 35 TIU, dan 45 TKP sesuai label sumber. Pilihan tidak diacak ulang. Gunakan kisi-kisi terbaru untuk menilai relevansi materi lama; jangan mengambil aturan seleksi dari teks soal.', '',
             '| Paket | TWK | TIU | TKP | Soal | Kunci/pembahasan |', '|---|---:|---:|---:|---|---|']
    all_items = []
    for entry in manifest['source_files']:
        path = ROOT / entry['local_file']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], path
        raw = json.loads(path.read_text()); assert len(raw) == 110
        assert Counter(x['kat'] for x in raw) == {'TWK': 30, 'TIU': 35, 'TKP': 45}
        all_items += raw
        n = entry['package']; qf = f'{n:02}-soal.md'; af = f'{n:02}-pembahasan.md'
        attribution = f'Copyright (c) 2026 Roki Fauzi — [MIT](LICENSE-JalurASN.txt). [JSON asli]({"../"+entry["local_file"]}) · [Sumber GitHub]({entry["url"]}).'
        q = [f'# JalurASN — tryout {n:02} — 110 soal', '', attribution, '', '[Daftar paket](README.md) · [Catatan sumber dan batas pemeriksaan](../SUMBER-DAN-CAKUPAN.md)', '',
             'Pilihan dan urutan dipertahankan sesuai sumber. Kerjakan sebelum membuka pembahasan. Label kategori mengikuti sumber; beberapa soal lama memerlukan kehati-hatian.', '']
        a = [f'# JalurASN — pembahasan tryout {n:02}', '', attribution, '', f'[Soal]({qf}) · [Daftar paket](README.md)', '',
             '**Kunci dan uraian di bawah berasal dari sumber, bukan pengesahan kebenaran setiap butir.** Catatan editorial ditampilkan terpisah. Bobot TKP merupakan bobot latihan sumber, bukan publikasi resmi BKN.', '']
        previous = None
        for x in raw:
            assert set(x['o']) == set(LETTERS), x['id']
            if x['kat'] != previous:
                q += [f'## {x["kat"]}', '']; a += [f'## {x["kat"]}', '']; previous = x['kat']
            id = x['id']; anchor = id.lower()
            q += [f'### {id}', '', f'**Submateri sumber:** {x["sub"]}.', '', x['q'].rstrip(), '', '\n'.join(f'- {c}. {x["o"][c]}' for c in LETTERS), '']
            if x['kat'] == 'TKP':
                assert isinstance(x['s'], dict), id
                assert sorted(x['s'].values()) == [1, 2, 3, 4, 5], id
                best = max(x['s'], key=x['s'].get)
                a += [f'### {id} — pilihan terbaik sumber {best}', '', '| Opsi | Bobot sumber |', '|---|---:|']+[f'| {c} | {x["s"][c]} |' for c in LETTERS]+['']
            else:
                assert x['k'] in LETTERS, id
                a += [f'### {id} — kunci sumber {x["k"]}', '']
            a += ['**Pembahasan asli:**', '', x['p'], '']
            if id in excluded:
                a += ['**Catatan editorial:** '+excluded[id], '']
            if id in curated:
                local = curated[id]
                if local['id'] in changed or id in old_edits:
                    a += [f'**Catatan editorial:** Ada peninjauan label/redaksi/pembahasan/bobot pada [versi terkurasi](../bank-soal-internet/{local["answer_file"]}#{local["id"].lower()}). Huruf jawaban versi terkurasi berbeda karena opsi diacak; cocokkan isi opsi.', '']
            a += [f'[Kembali ke soal]({qf}#{anchor})', '']
        q += [f'[Buka pembahasan setelah selesai]({af})', '']
        out['tryout-jalurasn/'+qf] = '\n'.join(q); out['tryout-jalurasn/'+af] = '\n'.join(a)
        index.append(f'| {n:02} | 30 | 35 | 45 | [Kerjakan]({qf}) | [Koreksi]({af}) |')
    unique = len({' '.join(x['q'].lower().split()) for x in all_items})
    index += ['', f'Jumlah 1.100 adalah entri, bukan klaim unik: terdapat **{unique} teks pertanyaan unik** setelah normalisasi huruf/spasi. Konsep dan pola dapat berulang. Bank terkurasi 500 merupakan bagian dari paket sumber; jangan menjumlahkannya sebagai 500 soal baru.', '']
    out['tryout-jalurasn/README.md'] = '\n'.join(index)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true'); args = parser.parse_args()
    local = load('data/soal-lokal-250.json'); curated = load('bank-soal-internet/sumber/soal-terkurasi-500.json')
    for item in curated:
        if item['category'] == 'TKP':
            item['weights'] = item['scores']
            item['answer'] = max(item['scores'], key=item['scores'].get)
    validate(local); validate(curated)
    assert Counter(x['category'] for x in local) == {'TWK': 50, 'TIU': 150, 'TKP': 50}
    outputs = {}; render_local(local, outputs); render_curated(curated, outputs); render_tryouts(outputs)
    stale = []
    for name, body in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text() != body:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text(body)
    if stale:
        raise SystemExit('Keluaran tidak sinkron: '+', '.join(stale))
    print(f'{"Diperiksa" if args.check else "Ditulis"}: {len(outputs)} berkas; 250 lokal, 500 terkurasi, 1.100 entri tryout (tumpang tindih).')


if __name__ == '__main__':
    main()
