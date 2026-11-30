# 02 Kisi kisi dan ringkasan materi

[Indeks](README.md) | [Sebelumnya: sumber](01-dasar-resmi-dan-sumber.md) | [Berikutnya: soal](03-latihan-pilihan-ganda.md)

Enam nama bidang mengikuti [R1](01-dasar-resmi-dan-sumber.md). **Semua rincian kemampuan, contoh, dan pembagian soal di bawah merupakan penjabaran belajar**, bukan rincian resmi yang diklaim tercantum dalam surat. Pembagian delapan soal per bidang dibuat seimbang untuk diagnosis awal, bukan perkiraan bobot ujian.

## Peta latihan

Tabel berikut memakai nomor **diagnostik lama 1–48**. Untuk paket lengkap, lihat [peta seluruh 204 soal](bank-soal-orisinal/cakupan.md) dengan nomor baru 001–204 dan pembagian 34 per bidang.

| Bidang resmi | Penjabaran kemampuan belajar | Nomor soal | Bukti penguasaan |
|---|---|---|---|
| IT Enterprise | Keselarasan layanan dan TI, arsitektur, tata kelola, peta jalan, akuntabilitas | 1–8 | Memilih investasi berdasarkan kebutuhan dan menjelaskan keputusan |
| Manajemen Layanan TI | Insiden, problem, perubahan, SLA, inventaris, kapasitas, pemulihan | 9–16 | Menyusun penanganan gangguan dan rencana perubahan |
| Pengelolaan Data | Model relasional, SQL, transaksi, indeks, kualitas, metadata, rekonsiliasi | 17–24 | Menulis query benar dan menjelaskan ketidaksesuaian data |
| Manajemen Risiko TI | Ancaman, kerentanan, kontrol, risiko residual, akses, bukti insiden | 25–32 | Merumuskan risiko, kontrol, pemilik, dan verifikasinya |
| Infrastruktur TI | Subnet, DNS, routing, Linux, firewall, virtualisasi, kapasitas | 33–40 | Mengisolasi gangguan dengan bukti |
| Sistem Informasi dan Multimedia | Kebutuhan, API, algoritma, pengujian, keamanan aplikasi, aksesibilitas, spasial | 41–48 | Menjelaskan desain, kasus uji, dan penyajian yang sesuai |

## 1 IT Enterprise

Mulai dari kebutuhan layanan: siapa pengguna, apa hasil yang diperlukan, siapa pemilik proses, dan bagaimana keberhasilan diukur. Peta kondisi saat ini memperlihatkan hubungan proses, data, aplikasi, dan infrastruktur. Kondisi target serta analisis kesenjangan menjadi dasar urutan perubahan.

Bedakan **tata kelola** yang menetapkan arah dan pengawasan dengan **manajemen** yang melaksanakan pekerjaan. Keputusan teknologi memerlukan pertimbangan manfaat, risiko, biaya selama masa pakai, kemampuan pemeliharaan, dan ketergantungan vendor. Kerangka seperti COBIT atau TOGAF adalah bahan pengayaan; sertifikasi tidak diasumsikan wajib untuk SKB.

Latih keluaran: peta aplikasi, daftar duplikasi, matriks tanggung jawab, analisis pilihan, dan peta jalan. Untuk konteks layanan pemerintah, perhatikan keterhubungan antarunit serta akses masyarakat, bukan hanya keberhasilan membangun aplikasi.

**Jebakan:** menganggap pembelian platform terbaru otomatis memperbaiki layanan; mengukur keberhasilan hanya dari jumlah aplikasi; menyamakan operator dengan pemilik keputusan.

## 2 Manajemen Layanan TI

Insiden memerlukan pemulihan layanan. Problem management menelusuri sebab gangguan berulang. Permintaan layanan yang sudah disediakan, seperti akses standar yang disetujui, berbeda dari gangguan layanan. Perubahan perlu alasan, penilaian dampak, persetujuan yang sesuai, uji, rencana pemulihan, dan pemeriksaan hasil.

SLA merupakan kesepakatan layanan. SLI adalah pengukuran; SLO adalah target pengukuran. Persentase ketersediaan memerlukan periode dan definisi downtime yang jelas. CMDB membantu mencatat configuration item beserta hubungannya; inventaris perangkat saja belum menggambarkan semua ketergantungan layanan.

RTO menyatakan target waktu pemulihan; RPO menyatakan batas kehilangan data dalam satuan waktu. Uji pemulihan perlu membuktikan bahwa data dan layanan dapat digunakan, bukan sekadar melihat status backup berhasil. Contoh perhitungan: target ketersediaan 99,9% selama 30 hari tanpa pengecualian memberi anggaran downtime `0,001 × 30 × 24 × 60 = 43,2 menit`.

**Jebakan:** selalu mendahulukan pencarian akar sebab walaupun layanan kritis belum dipulihkan; menganggap emergency change bebas pencatatan; menyamakan replikasi dengan perlindungan dari semua kehilangan data.

## 3 Pengelolaan Data

Kuasai primary key, foreign key, kardinalitas, normalisasi, constraint, dan definisi satu baris data. Sebelum membuat agregasi, tentukan grain: satu baris mewakili pemohon, permohonan, atau pembayaran. Join satu-ke-banyak dapat menggandakan jumlah yang dihitung.

Transaksi mengelompokkan perubahan agar diperlakukan sebagai satu kesatuan; pahami COMMIT dan ROLLBACK [T1](01-dasar-resmi-dan-sumber.md). LEFT JOIN mempertahankan baris kiri tanpa pasangan [T2](01-dasar-resmi-dan-sumber.md). Indeks dapat membantu akses tetapi memerlukan biaya tulis dan ruang [T3](01-dasar-resmi-dan-sumber.md).

Latih SQL: `WHERE` menyaring baris sebelum agregasi; `HAVING` menyaring kelompok; gunakan `IS NULL` untuk memeriksa NULL. Kualitas data meliputi validitas, kelengkapan, konsistensi, dan keunikan. Metadata memperjelas makna, satuan, periode, serta asal data. Rekonsiliasi memerlukan definisi dan cakupan yang sama.

**Jebakan:** `COUNT(*)` pada LEFT JOIN tidak selalu menghitung banyak anak dengan benar; penambahan indeks ke semua kolom; menyamakan format tanggal yang seragam dengan data yang pasti benar.

## 4 Manajemen Risiko TI

Rumuskan risiko secara konkret: kejadian yang mungkin terjadi, penyebab, aset/layanan terdampak, konsekuensi, dan pemiliknya. Bedakan ancaman dari kelemahan yang memungkinkan ancaman menimbulkan dampak. Nilai kemungkinan dan dampak sesuai metode yang ditetapkan; matriks numerik latihan bukan standar universal.

Risiko inheren dinilai sebelum memperhitungkan kontrol yang sedang dianalisis; risiko residual memperhitungkan kontrol tersebut. Perlakuan dapat mengurangi, menghindari, membagi/mengalihkan, atau menerima risiko melalui pihak berwenang. Membeli layanan vendor tidak menghapus kebutuhan pengawasan.

Latih least privilege dan pemeriksaan izin atas setiap permintaan [T4](01-dasar-resmi-dan-sumber.md). Pisahkan autentikasi dari otorisasi. Audit trail perlu menunjukkan pelaku dan tindakan; data sensitif tidak perlu disalin seluruhnya untuk membuktikan suatu kejadian. Saat insiden, koordinasikan pembatasan dampak dan perlindungan bukti.

**Jebakan:** menganggap penerimaan risiko boleh diputuskan teknisi sendiri; menghapus log agar server cepat pulih; menyebut sistem aman hanya karena temuan alat pemindai nol.

## 5 Infrastruktur TI

Telusuri alur akses: resolusi nama, jalur jaringan, koneksi transport, TLS, proxy, aplikasi, dan dependensi. Ping berhasil tidak membuktikan port aplikasi dapat diakses; port terbuka tidak membuktikan fungsi bisnis berjalan. Pilih pemeriksaan berdasarkan hipotesis.

Untuk IPv4 konvensional, subnet `/p` memiliki `2^(32-p)` alamat; biasanya dua dipakai sebagai network dan broadcast. Rumus host `2^(32-p)-2` tidak diterapkan sembarang pada `/31`, `/32`, atau aturan cloud khusus. `/26` memiliki 64 alamat dan 62 host konvensional. DNS memetakan nama; routing menentukan jalur antarjaringan; firewall mengendalikan lalu lintas sesuai aturan.

Di Linux, pahami izin file, proses, service, penggunaan CPU/memori/disk, dan log. Pada kapasitas, bedakan sumber daya yang penuh dengan sumber daya yang hanya tampak sibuk sesaat. Redundansi harus mempertimbangkan lokasi dan komponen yang dapat gagal bersamaan.

**Jebakan:** menambah CPU saat akar masalah ada pada disk; membuka firewall ke semua jaringan tanpa bukti; dua server di host fisik sama dianggap menghilangkan risiko host.

## 6 Sistem Informasi dan Multimedia

Bedakan kebutuhan fungsional dan nonfungsional. Turunkan aturan bisnis menjadi kriteria penerimaan yang dapat diuji. Pahami desain modul, struktur data, kompleksitas dasar, kontrak API, validasi, penanganan error, dan kompatibilitas perubahan.

Untuk API, idempotensi membahas efek yang dimaksud dari permintaan identik yang diulang, bukan kewajiban respons selalu sama [T6](01-dasar-resmi-dan-sumber.md). Uji unit, integrasi, regresi, dan penerimaan memiliki tujuan berbeda. Gunakan parameter SQL [T5](01-dasar-resmi-dan-sumber.md) serta otorisasi server [T4](01-dasar-resmi-dan-sumber.md).

Pada multimedia, pertimbangkan tujuan komunikasi, storyboard, format, ukuran berkas, ketajaman, dan aksesibilitas. W3C membedakan alternatif teks untuk gambar informatif, dekoratif, dan fungsional [T7](01-dasar-resmi-dan-sumber.md). Untuk data spasial, pahami sistem referensi koordinat sebelum menggabungkan layer.

**Jebakan:** memvalidasi hanya di browser; menguji hanya keberhasilan; memberi deskripsi visual ikon tanpa menjelaskan fungsi; menggabungkan koordinat berbeda tanpa transformasi.
