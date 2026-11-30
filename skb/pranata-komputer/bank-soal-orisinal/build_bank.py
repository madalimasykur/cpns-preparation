"""Render the reviewed question data as linked Markdown; standard library only."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOMAINS = [
    ('01-enterprise', 'IT Enterprise'),
    ('02-layanan', 'Manajemen Layanan TI'),
    ('03-data', 'Pengelolaan Data'),
    ('04-risiko', 'Manajemen Risiko TI'),
    ('05-infrastruktur', 'Infrastruktur TI'),
    ('06-sistem-multimedia', 'Sistem Informasi dan Multimedia'),
]


def render():
    all_rows = []
    index = ['# Bank 204 soal orisinal SKB Pranata Komputer Ahli Pertama', '',
             '[Indeks utama](../README.md) | [Sumber internet terpisah](../sumber-internet/README.md) | [Latihan non CAT](../latihan-non-cat/README.md)', '',
             'Bank ini berisi **204 soal unik**: 48 soal diagnostik sebelumnya yang dimasukkan kembali, ditambah **156 soal baru**. Paket diagnostik lama adalah subset, bukan tambahan 48 soal lagi. Enam studi kasus lama juga tidak dihitung sebagai soal pilihan ganda.', '',
             'Semua soal ditulis untuk belajar. Rujukan menunjukkan konsep yang dipelajari, bukan asal salinan soal. Enam bidang mengikuti acuan 2024; pembagian 34 soal per bidang adalah keputusan latihan, bukan bobot ujian. Kesulitan merupakan estimasi penyusun, belum hasil kalibrasi peserta.', '',
             'Nomor baru 001–204 dipakai di seluruh bank. Nomor diagnostik lama ditunjukkan pada pembahasan dan peta cakupan untuk menghindari kebingungan.', '',
             '| Bidang | Nomor | Soal | Pembahasan |', '|---|---|---|---|']
    coverage = ['# Peta cakupan dan asal soal', '', '[Indeks](README.md)', '',
                'Asal orisinal berarti susunan penyusun; penggunaan referensi konsep tidak mengubahnya menjadi soal internet. Tidak ada soal yang diklaim sebagai soal asli ujian.', '',
                '| Nomor baru | Bidang | Topik | Kesulitan | Asal |', '|---|---|---|---|---|']
    for domain_idx, (slug, title) in enumerate(DOMAINS):
        rows = json.loads((ROOT / 'data' / f'{slug}.json').read_text())
        assert len(rows) == 34, (slug, len(rows))
        qs = [f'# {title} Soal', '', '[Indeks bank](README.md) | ' + f'[Kunci dan pembahasan]({slug}-pembahasan.md)', '',
              'Pilih satu jawaban terbaik A–E berdasarkan kondisi soal. Batas kondisi yang ditulis mengungguli asumsi tambahan. Skor mandiri benar 1, salah/kosong 0.', '']
        ans = [f'# {title} Kunci dan pembahasan', '', '[Indeks bank](README.md) | ' + f'[Kembali ke soal]({slug}-soal.md)', '',
               'Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.', '']
        for offset, row in enumerate(rows):
            num = domain_idx * 34 + offset + 1
            row['id'] = f'{num:03d}'
            assert len(row['options']) == 5 and len(set(row['options'])) == 5, num
            assert row['answer'] in 'ABCDE', num
            assert row['explanation'].strip() and row['references'], num
            qs += [f'### Soal {num:03d}', '', f"**Topik:** {row['topic']} · **Tingkat:** {row['difficulty']}", '', row['question'], '']
            qs += [f'- {letter}. {option}' for letter, option in zip('ABCDE', row['options'])]
            qs += ['']
            ans += [f'### Pembahasan {num:03d}', '', f"**Jawaban {row['answer']} — {row['options']['ABCDE'.index(row['answer'])]}**", '', row['explanation'], '',
                    f"**Rujukan konsep:** {row['references']}. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).", '', f"**Asal:** {row['origin']}.", '']
            coverage.append(f"| {num:03d} | {title} | {row['topic']} | {row['difficulty']} | {row['origin']} |")
            all_rows.append(row)
        (ROOT / f'{slug}-soal.md').write_text('\n'.join(qs).rstrip() + '\n')
        (ROOT / f'{slug}-pembahasan.md').write_text('\n'.join(ans).rstrip() + '\n')
        first = domain_idx * 34 + 1
        index.append(f'| {title} | {first:03d}–{first+33:03d} | [34 soal]({slug}-soal.md) | [34 pembahasan]({slug}-pembahasan.md) |')
    normalized = [re.sub(r'\W+', '', r['question'].casefold()) for r in all_rows]
    assert len(set(normalized)) == 204, 'Duplicate question stems'
    index += ['', '## Cara belajar', '',
              'Kerjakan satu bidang dahulu, lalu campurkan bidang pada sesi berikutnya. Gunakan skor benar/34 untuk diagnosis bidang. Untuk seluruh bank, akurasi = benar/204 × 100%. Tidak ada passing grade resmi yang ditetapkan oleh paket ini.', '',
              '[Peta cakupan 204 soal](cakupan.md) memuat topik, kesulitan, dan asal. Soal serta kunci berada pada berkas berbeda agar latihan tidak langsung membocorkan jawaban.', '',
              'Data JSON menyimpan naskah, opsi, kunci, pembahasan, dan referensi. Untuk merender ulang setelah peninjauan data, jalankan `python bank-soal-orisinal/build_bank.py` dari folder paket. Skrip memeriksa kelengkapan struktur dan duplikasi persis; skrip tidak membuktikan seluruh konsep benar secara otomatis.']
    (ROOT / 'README.md').write_text('\n'.join(index) + '\n')
    (ROOT / 'cakupan.md').write_text('\n'.join(coverage) + '\n')
    print('Rendered 204 questions and 204 explanations across six domains.')


if __name__ == '__main__':
    render()
