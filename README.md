# CPNS Preparation Materials

Repositori ini berisi bahan belajar mandiri untuk persiapan **seleksi Calon Pegawai Negeri Sipil (CPNS)**, dengan pendalaman **Jabatan Fungsional Pranata Komputer Ahli Pertama**. Isinya mencakup ringkasan materi, latihan soal dan pembahasan, dokumen peraturan, referensi PDF, serta panduan mengenal profesi dan kompetensi jabatan. Saat ini, paket SKB dan panduan jabatan yang tersedia berfokus pada Pranata Komputer; struktur folder mendukung penambahan jabatan lain.

Materi dibagi menjadi **SKD — Seleksi Kompetensi Dasar**, yang menguji kompetensi dasar lintas jabatan, dan **SKB — Seleksi Kompetensi Bidang**, yang menilai kompetensi sesuai jabatan. Bagian SKD/SKB menggunakan Bahasa Indonesia; panduan profesi Pranata Komputer tersedia dalam Bahasa Inggris.

## Cakupan materi

- **SKD:** Tes Wawasan Kebangsaan (TWK), Tes Intelegensia Umum (TIU), dan Tes Karakteristik Pribadi (TKP), disertai latihan dan evaluasi.
- **Pendalaman TWK:** Pancasila, UUD 1945, lembaga negara beserta tugas dan kewenangannya, sejarah pembentukan Indonesia, presiden/wakil presiden, hak dan kewajiban warga, serta penerapan nilai kebangsaan.
- **SKB per bidang/jabatan:** struktur materi dapat diperluas untuk banyak bidang; saat ini tersedia Pranata Komputer, mencakup IT Enterprise, manajemen layanan TI, pengelolaan data, manajemen risiko TI, infrastruktur TI, serta sistem informasi dan multimedia.
- **Aturan seleksi:** tahapan administrasi, CAT, SKD/SKB, ambang batas, perhitungan nilai, pemeringkatan, dan batas penggunaan kisi-kisi berdasarkan tahun sumber.
- **Panduan jabatan:** pengenalan tugas, jenjang, kompetensi, dan persiapan per profesi; saat ini Pranata Komputer, termasuk kaitan pengalaman software engineering/perbankan dan tata kelola TI.

## Susunan folder

| Folder | Isi |
|---|---|
| [Peraturan CPNS](peraturan-cpns/README.md) | Indeks dasar hukum, aturan seleksi, penilaian, dan tautan unduhan |
| [Materi SKD](skd-cpns-materi/README.md) | Bab TWK, TIU, TKP, pendalaman sejarah/ketatanegaraan, ringkasan, dan rencana belajar |
| [Dokumen belajar TWK](skd-cpns-materi/dokumen-belajar/README.md) | Sumber UUD dan sejarah serta ringkasan empat bab yang dapat dibangun menjadi PDF |
| [Soal dan pembahasan SKD](skd-cpns-soal-pembahasan/README.md) | Latihan, pembahasan terpisah, lembar evaluasi, serta [bank 500 soal dari internet](skd-cpns-soal-pembahasan/bank-soal-internet/README.md) dengan atribusi dan catatan kurasi |
| [Indeks PDF latihan SKD](skd-cpns-referensi-pdf/README.md) | Tautan unduhan PDF pihak ketiga dan catatan penggunaannya |
| [Materi SKB per bidang](skb/README.md) | Indeks paket per jabatan; saat ini [Pranata Komputer](skb/pranata-komputer/README.md), dengan materi, soal, pembahasan, dan studi kasus |
| [Panduan jabatan](panduan-jabatan/README.md) | Indeks panduan per jabatan; saat ini [Pranata Komputer](panduan-jabatan/pranata-komputer/README.md) dalam Bahasa Inggris |
| [Indeks dokumen PDF](PDF-DOKUMEN.md) | Tautan unduhan dan tujuan pengelolaan salinan PDF; berkas tidak dilacak Git |

Repositori berfokus pada hasil akhir dan sumber yang relevan untuk belajar. Skrip unduhan, log, dan JSON pencatatan unduhan disimpan di direktori sementara di luar repositori. Data sumber soal, lisensi, serta atribusi tetap dipertahankan bersama materi terkait.

## Mulai belajar

1. Baca [dasar aturan seleksi](peraturan-cpns/README.md) dan cocokkan dengan tahun serta pengumuman instansi yang dilamar.
2. Pelajari [dasar sistem ujian](skd-cpns-materi/01-dasar-resmi-dan-sistem-ujian.md) dan [peta materi SKD](skd-cpns-materi/02-peta-materi.md), lalu ikuti bab TWK, TIU, dan TKP.
3. Untuk pendalaman TWK, baca [lembaga negara](skd-cpns-materi/14-twk-lembaga-negara.md), [sejarah Indonesia](skd-cpns-materi/15-twk-sejarah-indonesia.md), [presiden dan pemerintahan](skd-cpns-materi/16-twk-presiden-dan-pemerintahan.md), serta [rangkuman prioritas](skd-cpns-materi/17-twk-rangkuman-prioritas.md).
4. Kerjakan [latihan SKD](skd-cpns-soal-pembahasan/README.md) sebelum membuka pembahasan, lalu catat kesalahan dan ulangi materi yang belum dikuasai.
5. Pilih bidang pada [indeks materi SKB](skb/README.md). Saat ini tersedia [Pranata Komputer](skb/pranata-komputer/README.md), dengan [panduan profesi berbahasa Inggris](panduan-jabatan/pranata-komputer/README.md) sebagai pendamping.

## Sumber dan batas penggunaan

Materi ini merupakan kompilasi belajar mandiri, bukan terbitan resmi BKN/PANRB, bocoran soal, atau jaminan kelulusan. Penjabaran materi dan soal orisinal dibedakan dari naskah peraturan dan sumber pihak ketiga.

Acuan operasional seleksi yang dicatat adalah TA 2026. Materi pokok SKB Pranata Komputer yang berhasil diverifikasi masih bersumber dari TA 2024 dan ditandai sesuai tahunnya. Selalu periksa ketentuan terbaru serta pengumuman instansi; ketentuan tahun lama tidak otomatis berlaku untuk seleksi berikutnya.

PDF tidak disimpan di Git. Gunakan [indeks dokumen PDF](PDF-DOKUMEN.md) untuk mengunduh sumber dan mengelola salinan di folder Drive yang disediakan. PDF ringkasan lokal dapat dibuat dengan `make pdf` dari bab Markdown; berkas hasilnya tidak menggantikan naskah UUD/peraturan.

## Kredit dan sumber

Lihat [CREDITS.md](CREDITS.md) untuk asal bank soal, penulis/penerbit PDF, sumber pemerintah, referensi teknis, serta penjelasan atribusi dan lisensi pihak ketiga.

## Metadata GitHub

Teks siap-pakai untuk kolom About dan daftar topic repo tersedia di [GITHUB-METADATA.md](GITHUB-METADATA.md). Metadata ini perlu dimasukkan melalui pengaturan repository di GitHub.

## Lisensi

Karya orisinal dalam repositori ini menggunakan **[MIT License](LICENSE)**, Copyright (c) 2026 Ahmad Ali Masykur.

Dokumen pemerintah, PDF penerbit, dan materi pihak ketiga mengikuti ketentuan sumber masing-masing; keberadaannya dalam repositori tidak mengubahnya menjadi karya berlisensi MIT milik penyusun. Atribusi dan [lisensi MIT sumber bank soal JalurASN](skd-cpns-soal-pembahasan/bank-soal-internet/sumber/LICENSE-JalurASN.txt) tetap dipertahankan.
