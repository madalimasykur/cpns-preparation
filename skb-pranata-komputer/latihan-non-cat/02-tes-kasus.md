# Delapan tes kasus dengan pedoman pembahasan

[Indeks non CAT](README.md) | [Wawancara](01-wawancara.md) | [Diskusi](03-panel-dan-diskusi-kelompok.md)

Setiap kasus menghasilkan artefak yang dapat diperiksa. Lima aspek rubrik masing-masing maksimal 4, total 20; gunakan jangkar indeks. Perhitungan dan kriteria berasal dari skenario latihan, bukan angka wajib instansi. Peserta dapat menawarkan solusi berbeda jika asumsi serta bukti dijelaskan.

## K01 SQL pembayaran tanpa penggandaan

**Waktu:** 35 menit. **Bahan:** `permohonan(id, unit_id)` dan `pembayaran(id, permohonan_id, nominal, status)`. Semua ID primary key. Unit 1 mempunyai permohonan 101 dan 102; unit 2 mempunyai 103. Pembayaran: 101 memiliki 50 lunas dan 20 pending; 102 memiliki 30 lunas dan 10 lunas; 103 belum memiliki pembayaran.

**Tugas:** Tulis query jumlah permohonan dan total nominal lunas per unit, dengan permohonan tanpa pembayaran tetap dihitung. Nyatakan hasil dan alasan tidak menghitung langsung seluruh baris join sebagai permohonan.

**Contoh solusi:**

```sql
WITH lunas AS (
  SELECT permohonan_id, SUM(nominal) AS total
  FROM pembayaran
  WHERE status = 'lunas'
  GROUP BY permohonan_id
)
SELECT p.unit_id, COUNT(p.id) AS jumlah_permohonan,
       COALESCE(SUM(l.total), 0) AS total_lunas
FROM permohonan AS p
LEFT JOIN lunas AS l ON l.permohonan_id = p.id
GROUP BY p.unit_id
ORDER BY p.unit_id;
```

**Pembahasan:** Hasil unit 1: dua permohonan, total 90. Unit 2: satu permohonan, total 0. Agregasi anak membentuk satu baris per permohonan sebelum join. Join langsung menghasilkan dua baris lunas untuk 102 dan dapat menggandakan hitungan permohonan. Jika unit tanpa permohonan juga wajib muncul, diperlukan tabel unit sebagai sisi kiri tambahan.

**Rubrik:** grain 4; filter lunas 4; join/agregasi 4; hasil 4; penjelasan batas data 4. **Rujukan:** L16, T2.

## K02 Tinjauan kode pemindahan saldo

**Waktu:** 30 menit. **Pseudocode awal:** baca saldo akun A; jika cukup kurangi saldo A; panggil API eksternal; tambah saldo akun B; tulis log berisi token penuh; balas sukses. Tidak ada transaksi atau identitas permintaan.

**Tugas:** Identifikasi sedikitnya lima kegagalan dan tulis rancangan alur perbaikan. Pisahkan pilihan jika kedua akun berada dalam satu database dari pilihan jika pihak B merupakan sistem eksternal.

**Pembahasan:** Kegagalan dapat berupa lost update, debit tanpa kredit, retry menggandakan efek, timeout dengan status ambigu, log membocorkan token, dan validasi jumlah/otorisasi yang tidak jelas. Dalam satu database, gunakan transaksi dan perubahan atomik/konkurensi yang sesuai serta identitas bisnis unik. Untuk sistem eksternal, transaksi lokal tidak membuat panggilan jaringan atomik; perlukan state proses, pengiriman ulang aman, rekonsiliasi, dan kompensasi sesuai kontrak. Jangan menahan transaksi panjang tanpa menilai lock/timeout. Redaksi log dan laporkan status secara jujur.

**Rubrik:** masalah data 4; batas transaksi 4; idempotensi/status 4; keamanan 4; verifikasi/error path 4. **Rujukan:** L16, L20, N02, N06.

## K03 Rancangan API pekerjaan laporan

**Waktu:** 35 menit. Laporan memerlukan 5–15 menit. Klien bisa retry setelah timeout. Hanya petugas unit yang berwenang boleh meminta dan mengunduhnya. Satu permintaan bisnis tidak boleh menimbulkan beberapa pekerjaan identik akibat retry.

**Tugas:** Tulis kontrak endpoint pengajuan, status, dan unduh; contoh field status; penanganan retry dan kegagalan; lima kasus uji.

**Pembahasan:** Endpoint pengajuan dapat mengembalikan 202 dan identitas pekerjaan. Terapkan kunci idempotensi dalam lingkup pemohon/operasi, simpan hasil penerimaan, dan tentukan perilaku jika kunci sama dipakai untuk payload berbeda. Status misalnya queued, running, succeeded, failed dengan keluaran yang aman. Otorisasi berlaku pada status dan unduh, bukan hanya pengajuan. Batasi masa simpan dan kapasitas sesuai kebutuhan. Uji retry, konflik payload, pengguna unit lain, kegagalan worker, serta hasil yang belum tersedia. Jangan mengklaim penerimaan sebagai laporan final berhasil.

**Rubrik:** kontrak 4; state/error 4; idempotensi 4; otorisasi 4; kasus uji 4. **Rujukan:** T6, T4, L20.

## K04 Perencanaan subnet bertahap

**Waktu:** 30 menit. Tersedia `192.168.50.0/24`. Dibutuhkan subnet konvensional untuk A=100 host, B=50 host, C=20 host, tanpa tumpang tindih. Asumsi network dan broadcast tidak digunakan host; tidak ada reservasi khusus cloud.

**Tugas:** Tentukan prefix, network, host pertama/terakhir, broadcast, dan alamat gateway usulan. Jelaskan sisa blok serta satu risiko pertumbuhan.

**Contoh pembahasan:** Alokasikan terbesar dahulu. A=`192.168.50.0/25`, host .1–.126, broadcast .127, gateway .1. B=`192.168.50.128/26`, host .129–.190, broadcast .191, gateway .129. C=`192.168.50.192/27`, host .193–.222, broadcast .223, gateway .193. Sisa `.224/27` mempunyai 32 alamat. Gateway usulan bukan kewajiban selalu alamat pertama. Pertumbuhan A melewati 126 host memerlukan penilaian perubahan alokasi/routing.

**Rubrik:** ukuran blok 4; alignment/tidak overlap 4; rentang 4; gateway 4; sisa/pertumbuhan 4. **Rujukan:** T11, N10.

## K05 Prioritas insiden dari bukti

**Waktu:** 25 menit. Pukul 10.00 pengiriman formulir gagal 40% pada semua unit. CPU aplikasi 35%, koneksi database hampir mencapai batas, latensi query naik. Pukul 09.50 deployment menambah query per item; tidak ada perubahan jaringan terlapor. Rollback tersedia dan kompatibel menurut catatan rilis, tetapi belum dijalankan.

**Tugas:** Susun tiga hipotesis berurutan, bukti yang diperiksa, tindakan pemulihan yang disarankan, komunikasi, dan kriteria selesai.

**Pembahasan:** Perubahan query dan tekanan koneksi memberi hipotesis kuat, bukan kepastian. Periksa perbandingan sebelum/sesudah, jumlah query, pool, transaksi lama, dan error. Jika ambang rollback serta otorisasinya terpenuhi, rollback terkontrol dapat dipilih lalu verifikasi alur pengiriman dan data. Jangan menambah worker tanpa menilai tekanan database. Komunikasikan dampak dan pembaruan; lanjutkan problem review serta uji beban regresi setelah stabil.

**Rubrik:** hipotesis/bukti 4; pemulihan 4; integritas 4; komunikasi 4; verifikasi/tindak lanjut 4. **Rujukan:** L14, L21, N03, N07.

## K06 Evaluasi pilihan platform

**Waktu:** 40 menit. Alternatif A memakai sistem yang ada: biaya awal 60 juta dan operasi 20 juta/tahun. B sistem baru: awal 100 juta dan operasi 8 juta/tahun. Periode tiga tahun; operasi dihitung tiga kali; tanpa diskonto, pajak, atau nilai sisa. A memenuhi 90% kebutuhan wajib; B 100%, tetapi migrasi B belum diuji.

**Tugas:** Hitung biaya, identifikasi ketidakcukupan informasi, dan buat rekomendasi bersyarat satu halaman. Jangan menjumlahkan persentase kebutuhan seolah semua kebutuhan wajib dapat saling menggantikan.

**Pembahasan:** A=120 juta; B=124 juta. Selisih kecil belum menentukan pilihan: kebutuhan wajib yang belum dipenuhi A perlu dijelaskan dan dihitung biaya pemenuhannya. B memerlukan bukti migrasi, dukungan, dan risiko transisi. Rekomendasi dapat berupa fit-gap/pilot terbatas sebelum komitmen, dengan kriteria dan penanggung jawab. Bobot penilaian harus disepakati; jangan mengarang bahwa opsi termurah selalu layak.

**Rubrik:** perhitungan 4; kebutuhan wajib 4; risiko transisi 4; perbandingan sebanding 4; rekomendasi/kriteria keputusan 4. **Rujukan:** L13, L20.

## K07 Latihan backup dan data recovery

**Waktu:** 35 menit. Target RTO=90 menit, RPO=10 menit. Gangguan pukul 14.00. Salinan terverifikasi sampai 13.55 tersedia, tetapi restore terukur 100 menit ditambah validasi 15 menit. Tim mengusulkan menyatakan target tercapai karena kehilangan data hanya lima menit.

**Tugas:** Evaluasi kedua target dan buat rencana perbaikan, pengujian ulang, serta informasi yang harus disampaikan kepada pemilik layanan.

**Pembahasan:** Titik data 13.55 memenuhi RPO pada asumsi kelengkapan transaksi terverifikasi. Pemulihan 115 menit melebihi RTO 90 menit sebanyak 25 menit; target pulih 15.30, hasil latihan 15.55 jika mulai tepat 14.00 tanpa waktu lain. Jika deteksi/aktivasi menambah waktu, hasil lebih buruk. Optimasi pemulihan/validasi perlu diuji tanpa menghapus langkah penting. Sampaikan gap apa adanya; jangan mengubah definisi selesai hanya agar lulus.

**Rubrik:** RPO 4; RTO 4; asumsi/integritas 4; perbaikan/uji 4; komunikasi 4. **Rujukan:** L21, N04.

## K08 Uji portal multimedia yang inklusif

**Waktu:** 35 menit. Portal menampilkan infografik prosedur sebagai satu gambar, video tanpa teks, dan formulir ber-placeholder tanpa label. Target pengguna mencakup jaringan lambat serta pembaca layar. Tim memiliki satu minggu untuk perbaikan.

**Tugas:** Susun prioritas, minimal enam kriteria penerimaan, contoh pengujian manual, dan bukti bahwa isi prosedur tetap akurat.

**Pembahasan:** Sediakan informasi prosedur sebagai teks terstruktur, nama aksi tombol, label form, kesalahan yang dapat dipahami, serta alternatif media sesuai kebutuhan. Optimalkan ukuran gambar tanpa menghilangkan informasi penting. Tetapkan perangkat/jaringan uji dan metrik kinerja yang disetujui, lalu ukur. Uji keyboard serta teknologi bantu yang tersedia dan verifikasi isi dengan pemilik proses. Hindari memberi alt sangat panjang sebagai satu-satunya pengganti struktur informasi kompleks. Batas satu minggu memerlukan lingkup dan risiko sisa yang jelas.

**Rubrik:** prioritas 4; aksesibilitas 4; performa terukur 4; akurasi isi 4; bukti uji dan batas 4. **Rujukan:** T7, N18, L20.
