# 03 — Perhitungan nilai dan kelulusan

[Indeks](README.md) · [Kisi-kisi](04-kisi-kisi.md)

Acuan angka TA 2026: [PDF KepmenPANRB 674/2026](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf), Lampiran I F–H dan Lampiran II. Acuan pemeringkatan dan integrasi: [PermenPANRB 18/2026](https://data-jdih.menpan.go.id/dokumen/2026permenpanrb018.pdf), Pasal 28 dan 40. Contoh di bawah adalah simulasi aritmetika, bukan hasil seleksi peserta.

## 1. Skor mentah SKD

| Tes | Jumlah soal | Skor jawaban | Maksimum |
|---|---:|---|---:|
| TWK | 30 | Benar 5, salah/kosong 0 | 150 |
| TIU | 35 | Benar 5, salah/kosong 0 | 175 |
| TKP | 45 | Pilihan bernilai 1–5, kosong 0 | 225 |
| Total | 110 | TWK + TIU + TKP | 550 |

Misalnya TWK benar 20 menghasilkan 100; TIU benar 24 menghasilkan 120; jumlah skor pilihan TKP 180. Total = **400**. Skor TKP dihitung dari bobot setiap pilihan, bukan hanya jumlah jawaban yang dianggap paling baik.

## 2. Ambang batas TA 2026

| Jenis kebutuhan yang dilamar | Syarat |
|---|---|
| Umum | TWK ≥65 **dan** TIU ≥80 **dan** TKP ≥166 |
| Khusus cum laude dan diaspora | Total ≥311 **dan** TIU ≥85 |
| Khusus penyandang disabilitas dan putra/putri Papua | Total ≥286 **dan** TIU ≥60 |
| Khusus olahragawan berprestasi | Berdasarkan nilai paling rendah pelamar pada kebutuhan khusus tersebut, sesuai Lampiran II C.3 |

Jenis kebutuhan ditentukan oleh lamaran/formasi dan persyaratannya. Tidak otomatis mengikuti kondisi pribadi ketika melamar kebutuhan umum.

Contoh kebutuhan umum: TWK 100 + TIU 75 + TKP 200 = 375, tetapi **tidak memenuhi ambang batas TIU**. Nilai 65 + 80 + 166 = 311 memenuhi tiga batas, tetapi belum menjamin masuk SKB.

## 3. Pemeringkatan untuk maju SKB

Pasal 28 ayat (5)–(7): pilih peringkat tertinggi yang memenuhi ambang batas, paling banyak tiga kali jumlah kebutuhan jabatan. Jika nilai SKD sama pada batas tersebut, bandingkan berturut-turut **TKP, TIU, TWK**. Jika tetap sama, peserta yang terikat nilai sama pada batas itu diikutkan SKB.

Contoh dua kursi: batas dasar enam peserta. Jika peserta peringkat keenam dan ketujuh sama total, periksa TKP lalu TIU lalu TWK; jika seluruhnya masih sama, keduanya maju. Karena pengecualian nilai sama, angka tiga kali kebutuhan bukan batas mutlak tanpa pengecualian.

## 4. Skor SKB dan tambahan khusus

SKB CAT: benar 5, salah/kosong 0. Maksimum **400** untuk 80 soal atau **500** untuk 100 soal. Jumlah yang berlaku mengikuti kategori materi jabatan pada petunjuk resmi, bukan pilihan peserta.

Lampiran I G.6–7 juga mengatur tambahan **10% dari nilai maksimal SKB** bagi peserta seleksi pengadaan SDM KDKMP/KNMP yang mempunyai hasil TPK ≥120. Nilai akhir setelah tambahan dibatasi sampai maksimum SKB. Ini **bukan bonus umum semua pelamar CPNS**; status peserta dan penerapannya harus sesuai dokumen resmi. Contoh aritmetika pada tes maksimum 500: skor 470 ditambah 50 dibatasi menjadi 500.

## 5. Normalisasi dan integrasi 40%–60%

Pasal 40 menetapkan bobot **SKD 40% dan SKB 60%**. Untuk simulasi SKB CAT saja, ubah masing-masing nilai ke skala 0–100 sebelum menerapkan bobot:

```text
SKD_100 = total_SKD / 550 × 100
SKB_100 = skor_SKB_yang_diakui / maksimum_SKB × 100
Nilai_integrasi = 0,40 × SKD_100 + 0,60 × SKB_100
```

Rumus normalisasi di atas menjabarkan bobot ke skala yang sama untuk belajar; bukan kutipan rumus tertulis Pasal 40. Hasil resmi tetap pengolahan Panselnas, termasuk perlakuan khusus yang berlaku. Jangan langsung menghitung `0,4 × skor mentah SKD + 0,6 × skor mentah SKB`, karena skor maksimum tes berbeda.

| Komponen contoh | Perhitungan | Kontribusi |
|---|---|---:|
| SKD 400 dari 550 | 400/550 × 40 | 29,090909… |
| SKB 400 dari 500, tanpa tes tambahan/bonus | 400/500 × 60 | 48 |
| Integrasi | 29,090909… + 48 | **77,090909…** |

Jika tes SKB berisi 80 soal dan peserta memperoleh 320 dari 400, persentase SKB juga 80%, sehingga kontribusinya tetap 48. Hindari pembulatan setiap komponen terlalu awal; angka contoh yang ditampilkan dapat dibulatkan, tetapi ketentuan presisi hasil resmi mengikuti pengolahan panitia.

## 6. Jika ada SKB tambahan

Bangun nilai keseluruhan SKB dari komponen yang **sudah disetarakan skalanya** dan bobot resmi instansi, baru gunakan bobot 60% pada integrasi nasional.

```text
SKB_100 = bobot_CAT × CAT_100 + Σ(bobot_tambahan_i × tambahan_i_100)
Nilai_integrasi = 0,40 × SKD_100 + 0,60 × SKB_100
```

Jumlah bobot internal SKB harus 1 (100%). Nilai komponen dan kriteria menggugurkan mengikuti pedoman, bukan asumsi semua tes berbobot sama.

Contoh hipotetis instansi pusat mengumumkan CAT 70%, praktik 20%, wawancara 10%: CAT 80/100, praktik 85/100, wawancara 90/100 menghasilkan SKB = 56 + 17 + 9 = **82**. Dengan SKD 400, integrasi = 29,090909… + 49,2 = **78,290909…**. Angka 70/20/10 adalah contoh yang memenuhi batas regulasi, bukan bobot resmi Pranata Komputer atau instansi tertentu.

Batas pusat/daerah berbeda; lihat [aturan tes tambahan](02-tahapan-dan-tata-tertib.md). Ketentuan tambahan khusus pada G.6–7 tidak diasumsikan menjadi komponen berbobot tersendiri ketika ada SKB tambahan; gunakan petunjuk resmi pengolahannya.

## 7. Nilai akhir sama dan penetapan kelulusan

Pasal 40 ayat (4) mengurutkan pemecah nilai akhir sama:

1. Total SKD tertinggi.
2. Jika sama, nilai TKP, lalu TIU, lalu TWK tertinggi.
3. Jika masih sama, IPK tertinggi untuk diploma/S-1/S-2/S-3; untuk SLTA/sederajat, rata-rata ijazah tertinggi.
4. Jika masih sama, usia tertinggi.

Ini berbeda dari pemecah nilai sama pada batas peserta SKB. Kelulusan akhir mempertimbangkan kebutuhan/formasi dan ketentuan pengisian kebutuhan belum terpenuhi (Pasal 40 ayat (5)–(7) dan Lampiran I H). Paket ini tidak mengasumsikan peserta dapat dipindah bebas ke formasi lain.

## Kekeliruan yang perlu dihindari

- Total SKD tinggi tidak menutupi nilai subtes yang di bawah ambang batas umum.
- Memenuhi ambang batas tidak otomatis maju SKB atau lulus akhir.
- Bobot internal SKB berbeda dari bobot nasional SKB 60%.
- Batas khusus bukan target kebutuhan umum.
- Tidak ada ambang batas SKB umum yang dibuat sendiri dari angka SKD; baca pedoman jabatan dan tes tambahan yang menggugurkan.
- Jangan memilih nilai tertinggi dari dua periode SKD secara sepihak; peraturan mengatur konsekuensi pilihan ikut ulang.
