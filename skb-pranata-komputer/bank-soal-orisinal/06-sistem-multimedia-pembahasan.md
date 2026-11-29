# Sistem Informasi dan Multimedia Kunci dan pembahasan

[Indeks bank](README.md) | [Kembali ke soal](06-sistem-multimedia-soal.md)

Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.

### Pembahasan 171

**Jawaban B — Pada beban 100 pengguna bersamaan dan dataset uji yang ditetapkan, p95 respons endpoint pencarian maksimal 2 detik.**

Beban, dataset, endpoint, metrik persentil, dan ambang ditentukan sehingga dapat diuji. Cepat/modern tanpa ukuran bersifat subjektif. Kriteria mutu seperti performa adalah nonfungsional. **Pelajari:** acceptance criteria terukur.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 41.

### Pembahasan 172

**Jawaban D — Efek yang dimaksud di server dari beberapa permintaan identik sama dengan satu permintaan.**

Idempotensi menyangkut efek yang dimaksud di server. Respons dapat berbeda dan tiap permintaan tetap dapat dicatat. Tidak semua metode idempoten; retry juga mempertimbangkan kontrak aplikasi. **Rujukan:** T6 bagian 9.2.2.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 42.

### Pembahasan 173

**Jawaban A — O(n).**

Kasus terburuk memeriksa n elemen, misalnya target tidak ada. Waktu bertumbuh sebanding n. O(log n) memerlukan algoritma/kondisi berbeda, misalnya binary search pada data terurut dengan akses sesuai. **Pelajari:** kompleksitas algoritma.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 43.

### Pembahasan 174

**Jawaban E — Menggunakan prepared statement atau query terparameterisasi.**

Parameter memisahkan nilai masukan dari struktur perintah SQL. HTTPS melindungi transport, bukan memperbaiki penyusunan query. Validasi input tetap dibutuhkan sesuai aturan data. **Rujukan:** T5.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 44.

### Pembahasan 175

**Jawaban C — Mengakses objek pengguna B memakai kredensial pengguna A dan memastikan akses ditolak.**

Identitas sah yang mencoba objek di luar haknya langsung menguji batas otorisasi. Pengujian login saja tidak mencakup akses lintas objek. **Rujukan:** T4; tambahkan kasus akses sah agar perbaikan tidak memblokir semua pengguna.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 45.

### Pembahasan 176

**Jawaban B — Pengujian regresi atas perilaku terkait.**

Regresi memeriksa apakah perubahan merusak perilaku yang sebelumnya berjalan. Sertakan kasus bug dan cakupan terkait; jangan menghapus tes lama hanya agar hasil lulus. **Pelajari:** pengujian perilaku.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 46.

### Pembahasan 177

**Jawaban D — Cetak halaman.**

Alternatif teks gambar fungsional menjelaskan aksi. Bentuk, warna, dan ukuran ikon tidak menjelaskan kegunaannya. Implementasi harus memberi accessible name yang tepat tanpa pengulangan yang mengganggu. **Rujukan:** T7.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 47.

### Pembahasan 178

**Jawaban A — Memeriksa definisi CRS dan melakukan transformasi yang sesuai ke sistem acuan bersama.**

Koordinat ditafsirkan menurut CRS sumber dan ditransformasikan bila perlu. Mengubah label CRS saja tidak mentransformasikan nilai. Pergeseran manual dapat menghasilkan peta menyesatkan. **Pelajari:** sistem referensi koordinat dan transformasi.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 48.

### Pembahasan 179

**Jawaban A — Petugas dapat menyetujui permohonan yang berada dalam kewenangannya**

Fungsional menjelaskan perilaku atau kemampuan layanan. Performa, pemulihan, ketersediaan, dan resource merupakan batas mutu atau operasi, walaupun saling memengaruhi desain fungsi.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 180

**Jawaban E — Memastikan kebutuhan dapat ditelusuri sampai bukti verifikasinya**

Traceability membantu menemukan kebutuhan yang belum diuji dan dampak perubahan. Hubungan dokumen tidak otomatis membuktikan perilaku benar; hasil uji tetap diperlukan.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 181

**Jawaban C — 17, 18, 35, 36**

Uji di sisi luar dan dalam kedua batas menemukan kesalahan inklusivitas. Kasus lain masih berguna, tetapi nilai tengah saja tidak memeriksa batas yang diminta.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 182

**Jawaban A — Memvalidasi transisi status pada server sesuai aturan dan kewenangan**

State machine atau aturan transisi menjaga perilaku bisnis di jalur server. UI membantu pengguna tetapi dapat dilewati dan tidak cukup sebagai penegakan aturan.

**Rujukan konsep:** L20, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 183

**Jawaban B — Membandingkan versi yang diharapkan dan menolak konflik untuk ditangani**

Pemeriksaan versi mendeteksi bahwa data sudah berubah sejak dibaca. Pengguna dapat memuat ulang atau menyelesaikan konflik; penulisan terakhir tanpa peringatan dapat menghilangkan perubahan.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 184

**Jawaban C — 201 Created**

201 menyatakan resource berhasil dibuat; header Location dapat menunjuk resource utama. Kode lain memiliki makna berbeda dan tidak dipilih hanya berdasarkan kebiasaan semua respons 200.

**Rujukan konsep:** T6. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 185

**Jawaban C — 202 Accepted dengan mekanisme status pekerjaan yang jelas**

202 menerima pemrosesan tanpa menjamin hasil akhir. Kontrak perlu cara memeriksa status atau memperoleh hasil agar klien tidak menganggap laporan sudah tersedia.

**Rujukan konsep:** T6. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 186

**Jawaban A — Respons dapat disimpan tetapi perlu validasi sebelum digunakan kembali sesuai aturan cache**

no-cache berbeda dari no-store. Ia mensyaratkan validasi sebelum pemakaian ulang, sehingga nama direktif tidak boleh ditafsirkan sebagai larangan penyimpanan total.

**Rujukan konsep:** N09. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 187

**Jawaban A — Klien yang mengandalkan kontrak string dapat rusak**

Tipe data merupakan bagian kontrak. Perubahan perlu penilaian kompatibilitas dan strategi transisi; nama yang sama tidak menjamin makna dan representasi tetap sesuai.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 188

**Jawaban B — Batas percobaan dan waktu total, backoff dengan jitter, serta operasi yang aman diulang**

Retry agresif dapat memperbesar beban. Timeout tidak menjamin server belum memproses; keamanan pengulangan dan batas waktu perlu dirancang bersama.

**Rujukan konsep:** L20, L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 189

**Jawaban B — Menyimpan perubahan dan catatan outbox dalam satu transaksi lalu menerbitkannya secara terkontrol**

Outbox mengikat perubahan lokal dan niat publikasi. Penerbitan dapat berulang, sehingga deduplikasi atau idempotensi konsumen tetap diperlukan; pola ini bukan jaminan exactly-once universal.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 190

**Jawaban D — Batch atau join data yang diperlukan sambil mengendalikan ukuran hasil**

Pola N+1 menambah round trip sebanding banyak item. Batch/join dapat mengurangi query, tetapi perlu menjaga grain, field yang diperlukan, dan batas hasil.

**Rujukan konsep:** L16, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 191

**Jawaban E — Stack**

Stack menerapkan LIFO sehingga operasi terakhir dapat diambil lebih dahulu. Queue mengeluarkan item paling awal, sehingga melayani pola berbeda.

**Rujukan konsep:** N21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 192

**Jawaban E — FIFO**

FIFO mengeluarkan item yang masuk lebih dahulu. Sistem nyata dapat menambah prioritas atau paralelisme, tetapi soal membatasi pada antrean berdasarkan urutan masuk.

**Rujukan konsep:** N21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 193

**Jawaban D — O(log n)**

Setiap langkah mengurangi ruang pencarian kira-kira separuh. Syarat data terurut dan akses yang sesuai penting; memakai algoritma itu pada data acak tidak menjamin jawaban benar.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 194

**Jawaban D — O(n squared)**

Ada n × n eksekusi badan loop, sehingga pertumbuhan kuadratik. Dua loop yang berurutan berbeda: biayanya menjumlah, bukan mengalikan.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 195

**Jawaban C — Integration test**

Tes memeriksa kerja bersama komponen aplikasi dan database. Cakupan itu berbeda dari unit yang terisolasi dan belum otomatis membuktikan seluruh proses bisnis pengguna.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 196

**Jawaban B — Menilai kesesuaian hasil dengan kebutuhan dan kriteria penerimaan**

Penerimaan berfokus pada kebutuhan yang disepakati. Ia tidak menghilangkan uji teknis lain dan harus memakai bukti, bukan sekadar persetujuan tanpa skenario.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 197

**Jawaban E — Output encoding sesuai konteks atau sanitasi teruji bila HTML memang diizinkan**

Input tidak tepercaya tidak boleh menjadi kode executable tanpa kontrol. Encoding bergantung konteks; jika rich HTML diizinkan, sanitasi perlu kebijakan yang tepat. TLS tidak mengubah HTML berbahaya menjadi aman.

**Rujukan konsep:** N15. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 198

**Jawaban C — Server dipakai mengakses tujuan internal atau metadata yang tidak semestinya**

Validasi tujuan, protokol, resolusi, dan batas jaringan diperlukan sesuai desain. Kendali redirect juga penting karena tujuan akhir dapat berbeda dari URL awal.

**Rujukan konsep:** N16. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 199

**Jawaban D — Validasi jenis/ukuran, penyimpanan aman, kontrol akses, dan nama internal terkelola**

Upload merupakan input tidak tepercaya. Validasi berlapis dan pemisahan lokasi mengurangi risiko eksekusi, traversal, atau pengungkapan; ekstensi saja mudah dipalsukan.

**Rujukan konsep:** N17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 200

**Jawaban A — Label yang terhubung secara programatik dengan kontrol serta instruksi yang diperlukan**

Label tetap membantu identifikasi kontrol dan teknologi bantu. Placeholder dapat hilang saat nilai diisi dan bukan pengganti label; instruksi/error perlu tetap dapat dipahami.

**Rujukan konsep:** N18. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 201

**Jawaban B — Vektor untuk bentuk yang dapat direpresentasikan secara geometris**

Representasi vektor dapat dirender ulang pada skala berbeda untuk bentuk geometris. Foto kompleks memiliki kebutuhan lain; tidak semua visual harus vektor.

**Rujukan konsep:** N23. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 202

**Jawaban E — Sebagian informasi dibuang sehingga hasil tidak selalu dapat mengembalikan data asli persis**

Lossy menukar informasi dengan penghematan ukuran menurut algoritma dan pengaturan. Nilai kualitas perlu diuji terhadap tujuan visual; untuk kebutuhan preservasi tertentu lossless lebih sesuai.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 203

**Jawaban A — Merencanakan urutan adegan, pesan, interaksi, dan kebutuhan media**

Storyboard menyelaraskan pesan dan urutan sebelum produksi mahal dilakukan. Ia tidak menggantikan pemeriksaan akurasi, hak penggunaan aset, atau aksesibilitas.

**Rujukan konsep:** L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 204

**Jawaban C — Raster**

Raster merepresentasikan ruang sebagai sel/grid; vektor memakai geometri seperti titik, garis, dan poligon. Pilihan model bergantung fenomena, resolusi, serta operasi analisis.

**Rujukan konsep:** N22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.
