# 01 Dasar resmi dan sumber

[Indeks](README.md) | [Berikutnya: kisi-kisi](02-kisi-kisi-dan-materi.md)

Penelusuran dilakukan **30 November 2026**. Sumber resmi pemerintah dipakai untuk lingkup seleksi dan jabatan. Dokumentasi penerbit teknis dipakai untuk konsep implementasi; dokumentasi tersebut tidak menetapkan isi SKB.

## Dasar materi dan seleksi

### R1 Materi pokok SKB CAT TA 2024

**Surat Menteri PANRB Nomor B/5457/M.SM.01.00/2024 tanggal 4 November 2024**, tentang Materi Pokok Soal Seleksi Kompetensi Bidang dengan CAT untuk Seleksi Pengadaan CPNS TA 2024.

- [PDF resmi pada situs BKN](https://www.bkn.go.id/storage/2024/11/5457_Materi-Pokok-SKB-dengan-CAT-Pengadaan-CPNS-TA-2024.pdf).
- Lokasi: lampiran **nomor 404**, halaman tercetak **91 dari 103**, halaman berkas **92 dari 104**.
- Jabatan: **Pranata Komputer Ahli Pertama**.
- Enam bidang resmi: IT Enterprise; Manajemen Layanan TI; Pengelolaan Data; Manajemen Risiko TI; Infrastruktur TI; Sistem Informasi dan Multimedia.
- Sumber menetapkan judul bidang, bukan bobot per bidang atau daftar subtopik rinci paket ini. Audit TI dapat dipelajari sebagai pengayaan yang berhubungan dengan tata kelola dan risiko; bukan bidang ketujuh pada daftar tersebut.

### R2 Lingkup profesi

**PermenPANRB Nomor 32 Tahun 2020 tentang Jabatan Fungsional Pranata Komputer**.

- [PDF di folder Drive](https://drive.google.com/drive/folders/1w9RdsCBhW_hUWP9v1XdIxN9_bO6gEkUf?usp=sharing) (berkas awalnya disediakan pengguna; keberadaan salinannya di Drive belum diperiksa).
- [Katalog resmi JDIH PANRB](https://jdih.menpan.go.id/dokumen-hukum/peraturan-menteri-pendayagunaan-aparatur-negara-dan-reformasi-birokrasi-nomor-32-tahun-2020-tentang-1076).
- Pasal 5 membedakan kategori keterampilan dan keahlian. Pasal 6–7 menjelaskan tugas serta unsur/subunsur. Pasal 8–9 membantu menghubungkan kegiatan dengan hasil kerja.
- Teks lokal dibaca langsung untuk lingkup tersebut. Tabel angka kredit historis tidak dipakai untuk menghitung angka kredit saat ini. Dokumen profesi tidak dengan sendirinya menetapkan distribusi soal CAT.

### R3 Kerangka pengadaan ASN yang diperiksa

**PermenPANRB Nomor 18 Tahun 2026 tentang Pengadaan Pegawai ASN**, [PDF JDIH PANRB](https://data-jdih.menpan.go.id/dokumen/2026permenpanrb018.pdf).

Pasal 29–30 mengatur SKB CAT dan penyusunan materi JF oleh instansi pembina. Pasal 31–33 mengatur tes tambahan; wawancara tidak otomatis ada pada setiap formasi. Pasal 40 memuat integrasi SKD 40% dan SKB 60%. Pasal 67 mencabut PermenPANRB 6/2024. Untuk seleksi yang dituju, baca pengumuman dan ketentuan yang berlaku pada tahun tersebut.

### R4 Mekanisme seleksi TA 2026

**KepmenPANRB Nomor 674 Tahun 2026**, [PDF JDIH PANRB](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf), Lampiran I bagian G, halaman tercetak 20.

Untuk TA 2026 dokumen memuat durasi CAT SKB 90 menit, atau 120 menit untuk kategori disabilitas sensorik netra yang disebutkan. Jumlah soal 80 untuk materi dominan perhitungan atau 100 untuk yang tidak dominan perhitungan; benar bernilai 5, salah/kosong 0. Paket ini tidak menetapkan sendiri kategori jabatan Pranata Komputer. Konfirmasikan jumlah yang berlaku pada petunjuk peserta. Ketentuan TA 2026 tidak diterapkan otomatis pada tahun lain.

## Sumber teknis untuk belajar

Sumber berikut adalah referensi primer penerbitnya. Bagian yang dibaca/digunakan dicatat agar peserta dapat menelusuri alasan pembahasan. URL `current` dapat berubah versi; fokus latihan adalah konsep, bukan hafalan nomor versi.

| ID | Sumber primer dan bagian | Digunakan untuk |
|---|---|---|
| T1 | [PostgreSQL Tutorial Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), transaksi, COMMIT dan ROLLBACK | Soal 19 dan latihan transaksi |
| T2 | [PostgreSQL Tutorial Joins](https://www.postgresql.org/docs/current/tutorial-join.html), outer join | Soal 18 dan studi kasus data |
| T3 | [PostgreSQL Indexes](https://www.postgresql.org/docs/current/indexes.html), manfaat dan overhead indeks | Soal 20 |
| T4 | [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), least privilege, deny by default, validasi izin setiap permintaan | Soal 25, 26, 45 dan kasus akses |
| T5 | [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), prepared statements | Soal 44 |
| T6 | [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), bagian 9.2.2 idempotent methods dan 15.5.4 Forbidden | Soal 42 dan kasus API |
| T7 | [W3C WAI Images Tutorial](https://www.w3.org/WAI/tutorials/images/), gambar informatif, dekoratif, fungsional | Soal 47 dan kasus multimedia |
| T8 | [NIST SP 800-34 Rev 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final), panduan contingency planning | Pengayaan pemulihan layanan; publikasi AS, bukan kewajiban hukum Indonesia |
| T9 | [BPS Prinsip Satu Data Indonesia](https://web-api.bps.go.id/download.php?f=OpIQB8u%2FUTWIV9ZbRZJzkllSWDdSME1xTU1HQzNDWmdhRU50T0lmM3BYdWp1cTZ1dFpFbDkyMHFONEpGeFBtb1dkOElUazhHSXpKZlkrblNqUEF0cUVXRTV4d1U1UjIwNVhtNjR5cUpJcjRLSTZTczY2bHdDMmV5cHNXMGZaQnNha2MxR0ZCaXo4amE0aVRoQ3ROV3lCTGZEcEpEUHl2L3hsdVJlaC9WTXFKMGtYZjNLOUlMb0FMMjFySzlDTmdhTUZFMGdiOWk2Rjl4b1pMRTdZc2VDT0pkRklmbVB3NVJ4c2dlTExKR3pwbnR0a25KRTE3U3VUOXFnYU0zVjhJeW1EMmxpTFVxZWpIQmh3cDBoRFRBZHN3TWMvM01XazlmNk03YVJBPT0%3D), ringkasan prinsip Perpres 39/2019 | Soal 23; tautan unduhan BPS dapat berubah |
| T10 | [Cisco Configure Inter-VLAN Routing with Catalyst Switches](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/41260-189.html), penjelasan Layer 3 dan verifikasi | Soal 37 serta diagnosis jaringan; contoh produk tidak berarti vendor wajib untuk ujian |
| T11 | [IETF RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html), notasi prefix dan blok alamat IPv4 | Konsep soal 33–34; hasil hitungan diperiksa mandiri |
| T12 | [ITATS OER Manajemen Risiko TI](https://itats.ac.id/sisteminformasi/oer/manajemen-risiko-ti/), deskripsi, capaian, worksheet, dan risk register | Pengayaan bidang risiko dan latihan menyusun register; laman menyatakan CC BY 4.0 |

T12 ditulis Adib Pakarbudi; katalog ITATS mencantumkan tahun 2025. [PDF modul yang dapat dibuka publik](https://itats.ac.id/sisteminformasi/wp-content/uploads/sites/6/2026/08/Modul_Ajar_Manajemen_Risiko_TI.pdf) juga berhasil dibuka. Halaman unduhan risk register gagal di-fetch; tidak diklaim telah dibaca isinya. Ini sumber primer institusi pendidikan penerbit, bukan peraturan atau modul resmi seleksi. T8 diperiksa pada halaman publikasi; paket tidak mengklaim telah menelaah seluruh isi panduan NIST.

Topik dasar seperti algoritma, jaringan, dan pengelolaan layanan dijabarkan sebagai kompetensi belajar yang dipetakan ke R1/R2. Istilah teknis dalam soal bukan kutipan pasal. Tidak ada klaim bahwa semua subtopik itu disebut satu per satu di lampiran R1.

## Hasil pencarian dan batas verifikasi

Pencarian mencakup materi pokok SKB Pranata Komputer pada situs BKN/PANRB, regulasi pengadaan terbaru pada JDIH PANRB, dan dokumentasi teknis resmi. Kisi-kisi jabatan yang berhasil diverifikasi adalah R1 tahun 2024. Penelusuran terbatas ini belum mendapatkan pengganti khusus jabatan untuk 2026. Situs bimbingan belajar tidak dipakai sebagai otoritas kisi-kisi. Tautan pengguna ditelaah pada [sumber pendamping](07-telaah-sumber-pendamping.md); soal paket tetap ditulis baru.

Pencarian tambahan ke BPS/Pusdiklat belum menghasilkan tautan langsung modul yang dapat diverifikasi pada domain resminya. Salinan yang muncul pada situs lain tidak dilabeli sebagai unduhan resmi BPS. [Katalog keamanan SPBE Kemendikdasmen](https://spbe.kemendikdasmen.go.id/downloads/detail/7) ditemukan untuk Peraturan BSSN 4/2021, tetapi akses halaman mengalami 502; hanya dicatat sebagai petunjuk pencarian, bukan isi yang dipakai untuk menetapkan kunci soal.

PDF Perpres 39/2019 dan halaman Perpres 95/2018 pada peraturan.go.id mengalami timeout saat akses. Karena itu paket memakai ringkasan resmi BPS untuk prinsip Satu Data dan tidak mengklaim pembacaan ulang penuh kedua regulasi melalui web.

## Pemeriksaan sebelum ujian

1. Cocokkan nama jabatan, jenjang, instansi, unit penempatan, dan tahun seleksi dengan pengumuman resmi.
2. Cari pengumuman materi SKB beserta perubahan/lampiran pada portal instansi, BKN, dan PANRB.
3. Pastikan format CAT, durasi, jumlah soal, tata tertib, serta tes tambahan yang benar-benar diumumkan.
4. Pisahkan bobot SKD/SKB, bobot CAT/tes tambahan, dan alokasi latihan per bidang; ketiganya berbeda.
5. Bila ada dokumen baru, dahulukan acuan resmi yang berlaku dan sesuaikan peta belajar. Jangan menganggap paket ini kisi-kisi final tahun berikutnya.
