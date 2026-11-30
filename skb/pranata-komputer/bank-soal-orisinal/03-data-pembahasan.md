# Pengelolaan Data Kunci dan pembahasan

[Indeks bank](README.md) | [Kembali ke soal](03-data-soal.md)

Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.

### Pembahasan 069

**Jawaban D — Foreign key permohonan.pemohon_id ke pemohon.id.**

Foreign key menegakkan referensi ke pemohon yang ada. Indeks nama tidak menjamin referensi. Aturan penghapusan parent tetap perlu dirancang; jangan menganggap harus cascade. **Pelajari:** integritas referensial.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 17.

### Pembahasan 070

**Jawaban A — `COUNT(p.id)`, dengan p.id primary key permohonan.**

Baris kiri tanpa pasangan menghasilkan kolom anak NULL. `COUNT(p.id)` mengabaikan NULL sehingga A=2, B=0. `COUNT(*)`, `COUNT(1)`, dan `COUNT(u.id)` menghitung baris hasil untuk B sehingga menjadi 1. **Rujukan:** T2; pelajari outer join dan agregasi.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 18.

### Pembahasan 071

**Jawaban E — Melakukan ROLLBACK dan menangani kegagalan secara eksplisit.**

ROLLBACK membatalkan perubahan transaksi yang belum dikomit. Mengulang satu perubahan di luar transaksi menghilangkan kesatuan perubahan. Aplikasi harus menangani kegagalan secara eksplisit. **Rujukan:** T1; pelajari atomicity.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 19.

### Pembahasan 072

**Jawaban C — Indeks menambah biaya penyimpanan dan pemeliharaan saat perubahan data.**

Indeks dapat membantu pencarian tetapi menambah ruang dan pemeliharaan saat penulisan. Pilih menurut pola query dan pengukuran, bukan otomatis semua kolom. Indeks tidak menggantikan transaksi. **Rujukan:** T3.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 20.

### Pembahasan 073

**Jawaban B — `HAVING COUNT(*) > 10` setelah GROUP BY.**

HAVING menyaring kelompok setelah agregasi. WHERE menyaring baris masukan sehingga tidak digunakan seperti opsi A. LIMIT membatasi jumlah hasil, bukan memilih kelompok berdasarkan totalnya. **Pelajari:** urutan logis SQL.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 21.

### Pembahasan 074

**Jawaban D — `tanggal_selesai IS NULL`.**

NULL diperiksa dengan `IS NULL`. Perbandingan `= NULL` tidak bernilai true; `'NULL'` adalah string. Angka 0 tidak secara umum berarti tanggal yang belum terisi. **Pelajari:** logika tiga nilai SQL.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 22.

### Pembahasan 075

**Jawaban A — Menyamakan definisi, cakupan, periode, serta metadata indikator.**

Populasi dan periode yang berbeda membuat total belum sebanding. Sepakati definisi dan metadata sebelum menilai perbedaan angka. Merata-ratakan atau menyamakan format berkas tidak memperbaiki makna. **Rujukan:** T9 untuk prinsip standar dan metadata; skenario adalah penjabaran.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 23.

### Pembahasan 076

**Jawaban E — Grain hasil JOIN menjadi per pasangan permohonan-lampiran, bukan per permohonan.**

Join satu-ke-banyak menghasilkan beberapa baris per permohonan. Agregasikan pada grain yang dimaksud; misalnya agregasi anak dahulu atau `COUNT(DISTINCT permohonan.id)` jika sesuai. Restart tidak memperbaiki kesalahan agregasi. **Rujukan:** T2 untuk join; penerapan oleh penyusun.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 24.

### Pembahasan 077

**Jawaban D — Memisahkan entitas unit dan mereferensikannya dengan kunci**

Pemisahan mengurangi anomali pembaruan karena atribut unit dikelola pada entitas yang tepat. Backup dan penyalinan tidak memperbaiki dependensi data yang keliru.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 078

**Jawaban C — Tabel penghubung penugasan yang mereferensikan permohonan dan reviewer**

Relasi banyak-ke-banyak dimodelkan melalui tabel asosiasi. Constraint pasangan dapat mencegah penugasan duplikat jika memang sesuai aturan; daftar dalam satu kolom menyulitkan integritas referensial.

**Rujukan konsep:** L16, N01. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 079

**Jawaban C — NOT NULL dan CHECK (jumlah > 0)**

CHECK dapat menerima hasil unknown akibat NULL, sehingga bukan pengganti NOT NULL. Default hanya memasok nilai bila tidak diberikan dan tidak menolak input negatif yang eksplisit.

**Rujukan konsep:** N01. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 080

**Jawaban A — PRIMARY KEY pada identitas transaksi**

Primary key memberi identitas unik sekaligus non-NULL. Indeks biasa membantu akses tetapi tidak menegakkan kedua aturan tersebut; pengurutan bukan constraint.

**Rujukan konsep:** N01. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 081

**Jawaban C — 3**

DISTINCT membuang duplikasi pada nilai yang dipilih. Tiga nilai berbeda tersisa; ini bukan agregasi jumlah seluruh transaksi.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 082

**Jawaban D — 3, 2, 15**

COUNT(*) menghitung baris; COUNT kolom dan AVG mengabaikan NULL. Rata-rata nilai diketahui adalah (10+20)/2, bukan dibagi tiga kecuali aturan bisnis mengubah NULL menjadi nol.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 083

**Jawaban A — 4**

UNION ALL mempertahankan seluruh baris termasuk duplikasi ID 2. UNION tanpa ALL menghasilkan tiga baris berbeda untuk satu kolom ini; pilih menurut kebutuhan bisnis.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 084

**Jawaban E — waktu >= DATE '2026-01-01' AND waktu < DATE '2026-02-01'**

Batas atas eksklusif mencakup seluruh hari terakhir tanpa menebak presisi timestamp. Tetapkan juga zona waktu pelaporan yang sesuai; tanggal akhir pada tengah malam tidak mewakili seluruh hari.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 085

**Jawaban C — NOT EXISTS dengan korelasi permohonan.unit_id = unit.id**

NOT EXISTS menguji ketiadaan baris pasangan. INNER JOIN justru memerlukan pasangan; urutan dan limit tidak menentukan relasi yang tidak ada.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 086

**Jawaban A — Pemetaan kode sumber ke referensi tujuan dan aturan penanganan nilai tidak cocok**

Mapping mempertahankan hubungan makna antar sumber. Nilai tidak cocok perlu ditangani dan dicatat; kecocokan format atau posisi baris tidak menjamin arti yang sama.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 087

**Jawaban E — Lineage dari sumber, transformasi, hingga indikator hasil**

Lineage mendukung penelusuran perhitungan dan koreksi sumber. Metadata tampilan tidak menjelaskan dari mana angka berasal atau bagaimana diolah.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 088

**Jawaban B — Grain fakta tetap jelas agar ukuran tidak dihitung berulang**

Grain menjadi dasar interpretasi ukuran dan hubungan dimensi. Join yang memperbanyak baris dapat menggandakan nilai, sehingga perlu validasi kardinalitas dan agregasi.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 089

**Jawaban A — Versi dimensi dengan masa berlaku dan referensi yang tepat dari fakta**

Versi dan interval berlaku memungkinkan analisis historis. Menimpa nilai mengubah interpretasi masa lalu; penerapannya tetap harus mencegah interval tumpang tindih yang tidak diinginkan.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 090

**Jawaban A — Validitas**

Kolom terisi menunjukkan kelengkapan, tetapi belum menunjukkan kesesuaian aturan. Validitas memeriksa format atau domain; format benar pun belum membuktikan nomor itu milik orang yang tepat.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 091

**Jawaban C — Pemeriksaan jumlah lolos, tetapi nilai, relasi, dan kelengkapan aturan tetap perlu diverifikasi**

Jumlah sama dapat menyembunyikan perubahan nilai, kehilangan baris yang diganti duplikat, atau kerusakan relasi. Rekonsiliasi perlu metrik yang sesuai dengan data serta aturan bisnis.

**Rujukan konsep:** L16, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 092

**Jawaban E — Setiap pernyataan membaca snapshot yang relevan pada awal pernyataan tersebut**

Read Committed tidak menjamin hasil antarpernyataan tetap sama. Ini berbeda dari dirty read; perubahan transaksi lain yang sudah COMMIT dapat terlihat pada pernyataan berikutnya.

**Rujukan konsep:** N02. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 093

**Jawaban C — Membatalkan dan mengulang keseluruhan transaksi secara terkontrol bila aman**

Kegagalan serialisasi berarti transaksi perlu dievaluasi ulang dengan pembacaan dan keputusan bisnisnya. Retry memerlukan batas, penanganan efek eksternal, dan idempotensi agar tidak menimbulkan duplikasi.

**Rujukan konsep:** N02. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 094

**Jawaban E — Lost update akibat pola baca lalu tulis tanpa pengendalian konkurensi**

Satu penulisan menimpa hasil yang lain. Gunakan perubahan atomik atau mekanisme konkurensi yang sesuai; menambah kapasitas server tidak memperbaiki pola pembaruan.

**Rujukan konsep:** L16, N02. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 095

**Jawaban A — Mengakses objek bersama dalam urutan konsisten dan menjaga transaksi singkat**

Urutan konsisten mengurangi siklus tunggu. Waktu tunggu hanya mengubah lamanya gejala; aplikasi tetap perlu menangani transaksi yang dibatalkan karena deadlock.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 096

**Jawaban B — ANALYZE benar-benar menjalankan pernyataan untuk memperoleh statistik aktual**

Statistik aktual memerlukan eksekusi. Jika pernyataannya menulis, pertimbangkan efeknya dan gunakan lingkungan/prosedur yang aman; jangan menjalankan sembarang operasi produksi untuk diagnosis.

**Rujukan konsep:** N03. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 097

**Jawaban D — Bisa wajar; nilai biaya dan ukuran data sebelum memaksa indeks**

Pemindaian penuh dapat lebih murah untuk tabel kecil atau seleksi besar. Rencana perlu dinilai dengan ukuran, statistik, serta waktu aktual, bukan aturan bahwa setiap query harus memakai indeks.

**Rujukan konsep:** N03. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 098

**Jawaban D — Memakai urutan deterministik dan strategi pagination yang sesuai perubahan data**

Tanpa urutan stabil, batas halaman tidak dapat diandalkan. Pada data berubah, keyset atau snapshot dapat membantu sesuai kebutuhan; OFFSET saja tidak menjamin konsistensi antarpermintaan.

**Rujukan konsep:** L16, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 099

**Jawaban C — Peran global, konfigurasi, dependensi, dan langkah restore yang mungkin di luar dump tersebut**

Dump database bukan salinan seluruh lingkungan. Objek global dan konfigurasi dapat memerlukan langkah lain; pemulihan harus diuji terhadap kebutuhan layanan.

**Rujukan konsep:** N04. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 100

**Jawaban D — Menetapkan tindakan berdasarkan tujuan, kewajiban retensi, otorisasi, dan kebijakan yang berlaku**

Retensi dan penghapusan memerlukan dasar serta kewenangan. Minimisasi tidak berarti mengabaikan kewajiban penyimpanan; penyimpanan tanpa batas juga bukan pilihan otomatis.

**Rujukan konsep:** L16, L18. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 101

**Jawaban A — Menentukan kunci dan kriteria identitas yang disepakati sebelum menggabungkan**

Nama bukan pengenal unik yang andal. Deduplikasi perlu aturan, bukti, penanganan pengecualian, dan jejak keputusan agar tidak mencampur orang berbeda.

**Rujukan konsep:** L16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 102

**Jawaban C — Identitas bisnis unik dan proses impor idempoten dengan pencatatan hasil**

Nama file bukan identitas transaksi yang cukup. Constraint dan proses yang mengenali input berulang melindungi dari retry maupun pengiriman yang memakai nama berbeda.

**Rujukan konsep:** L16, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.
