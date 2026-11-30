# Validasi bank soal

Pemeriksaan awal 30 November 2026. Perintah dijalankan dari root repository:

```bash
python -B tools/build_questions.py --check
python -B -m unittest discover -s tools -p 'test_questions.py' -v
git diff --check -- .
```

**Hasil pemeriksaan awal:** 11 pengujian lulus; pemeriksaan sinkronisasi 89 berkas lulus; `git diff --check -- .` lulus. Seluruh 40 SVG berhasil dirender menjadi PNG dan empat lembar kontak ditinjau visual. Sesudah pemeriksaan tersebut, variasi simbol SVG diperluas dari titik menjadi beragam bentuk geometri; perubahan terbaru belum menjalani ulang rangkaian pengujian ini.

## Pemeriksaan otomatis

- **250 soal lokal:** ID berurutan per bidang, lima opsi berbeda, kunci sah, pembahasan TWK/TIU tersedia, bobot TKP 1–5 lengkap dengan alasan per opsi, dan cakupan seluruh sepuluh subkompetensi TIU.
- **Hitungan:** kunci 15 soal berhitung, 15 deret, 10 perbandingan kuantitatif, dan 15 soal cerita baru diperiksa terhadap nilai rujukan; pecahan, peluang, kerja bersih, dan beberapa batasan analitis diuji terpisah.
- **40 gambar:** pada pemeriksaan awal, SVG valid, lima pilihan visual berbeda, satu hasil yang cocok dengan aturan, tidak ada pola soal identik secara struktur gambar, matriks memenuhi dua baris contoh, serta pasangan analogi membedakan empat transformasi yang digunakan. Ini tidak membuktikan mustahil menemukan aturan alternatif apa pun.
- **500 terkurasi:** ID dan kategori cocok sumber, kunci/opsi dipetakan dari huruf asli, label asli tersimpan terpisah. Bobot sumber dipertahankan kecuali koreksi P1-TKP-02 yang telah didokumentasikan.
- **1.100 tryout:** sepuluh berkas masing-masing 30 TWK/35 TIU/45 TKP, ID tidak berulang, SHA-256 cocok manifest, redaksi pertanyaan/pembahasan/opsi sumber muncul utuh dalam Markdown, dan lisensi MIT sama dengan arsip sebelumnya.
- Tautan lokal dan anchor ID soal, jumlah soal di halaman soal/pembahasan, serta sinkronisasi JSON–Markdown–SVG diperiksa.

## Pemeriksaan visual

Setelah variasi simbol geometri dibuat, seluruh 40 SVG kembali dirender menjadi PNG dan lembar kontak ditinjau. Simbol dan opsi terbaca; kisi tidak terpotong. Transkripsi jenis simbol dan posisi tersedia pada setiap soal. Rangkaian pengujian otomatis di atas berasal dari pemeriksaan awal dan belum diulang setelah perubahan variasi gambar.

## Batas hasil

Validasi struktur dan kunci hitungan tidak sama dengan audit substantif seluruh 1.100 kunci sumber. Paket sumber 06–10 dipertahankan utuh dan belum ditinjau satu per satu. Catatan masalah yang sudah dikenal ditampilkan pada pembahasan tryout, dan versi terkurasi ditautkan bila tersedia.

Skor TKP adalah editorial/sumber dan tidak diuji psikometrik. Varian angka maupun pola visual dapat mengulang keterampilan yang sama. Jumlah soal tidak menyatakan distribusi atau tingkat kesulitan CAT resmi.

## Pemeliharaan

Ubah soal lokal pada [data JSON](data/soal-lokal-250.json), atau soal terkurasi pada [JSON kurasi](bank-soal-internet/sumber/soal-terkurasi-500.json), lalu jalankan dari root repository:

```bash
python -B tools/build_questions.py
python -B tools/build_questions.py --check
python -B -m unittest discover -s tools -p 'test_questions.py' -v
```

JSON paket asli merupakan arsip berlisensi MIT dan tidak dikoreksi diam-diam. Catatan editorial diletakkan pada kurasi atau generator tampilan tryout. Generator menggunakan pustaka standar Python; tidak memerlukan unduhan dependensi.

[Indeks latihan](README.md) · [Sumber dan cakupan](SUMBER-DAN-CAKUPAN.md)
