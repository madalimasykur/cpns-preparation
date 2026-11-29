# Pengelolaan Data Soal

[Indeks bank](README.md) | [Kunci dan pembahasan](03-data-pembahasan.md)

Pilih satu jawaban terbaik A–E berdasarkan kondisi soal. Batas kondisi yang ditulis mengungguli asumsi tambahan. Skor mandiri benar 1, salah/kosong 0.

### Soal 069

**Topik:** Foreign key · **Tingkat:** Dasar

Satu pemohon dapat memiliki banyak permohonan. Setiap permohonan harus merujuk pemohon yang ada. Kontrol database yang paling tepat adalah …

- A. Indeks pada nama pemohon saja.
- B. Menyimpan semua permohonan sebagai teks di kolom nama.
- C. Menghapus primary key pemohon.
- D. Foreign key permohonan.pemohon_id ke pemohon.id.
- E. Mengandalkan warna baris spreadsheet.

### Soal 070

**Topik:** LEFT JOIN dan COUNT · **Tingkat:** Menengah

Tabel unit memuat unit A dan B. Tabel permohonan memuat dua baris milik A dan tidak ada milik B. Query menggunakan LEFT JOIN dari unit ke permohonan, dikelompokkan per unit. Agar hitungan B menjadi 0, ekspresi yang tepat adalah …

- A. `COUNT(p.id)`, dengan p.id primary key permohonan.
- B. `COUNT(*)`.
- C. `COUNT(u.id)`.
- D. `COUNT(1)`.
- E. `SUM(1)`.

### Soal 071

**Topik:** Rollback · **Tingkat:** Dasar

Dua perubahan saldo harus berhasil bersama. Di tengah transaksi eksplisit terjadi kesalahan dan perubahan belum di-COMMIT. Tindakan yang sesuai untuk membatalkan transaksi adalah …

- A. Mengirim respons sukses terlebih dahulu.
- B. Menambah indeks di kedua tabel.
- C. Menghapus log database.
- D. Mengulang salah satu perubahan di luar transaksi.
- E. Melakukan ROLLBACK dan menangani kegagalan secara eksplisit.

### Soal 072

**Topik:** Indeks · **Tingkat:** Dasar

Mengapa semua kolom tabel tidak otomatis perlu diberi indeks?

- A. Indeks hanya berlaku pada tabel kosong.
- B. Semua indeks selalu merusak konsistensi data.
- C. Indeks menambah biaya penyimpanan dan pemeliharaan saat perubahan data.
- D. Indeks tidak pernah membantu pencarian.
- E. Indeks menggantikan kebutuhan transaksi.

### Soal 073

**Topik:** HAVING · **Tingkat:** Dasar

Query ingin menampilkan unit yang memiliki lebih dari 10 permohonan. Penyaringan jumlah hasil agregasi dilakukan dengan …

- A. `WHERE COUNT(*) > 10` sebelum GROUP BY.
- B. `HAVING COUNT(*) > 10` setelah GROUP BY.
- C. `ORDER BY COUNT(*) > 10` saja.
- D. `LIMIT 10` saja.
- E. `DISTINCT 10`.

### Soal 074

**Topik:** NULL · **Tingkat:** Dasar

Untuk mengambil baris yang belum memiliki tanggal selesai, kondisi SQL yang tepat adalah …

- A. `tanggal_selesai = NULL`.
- B. `tanggal_selesai = 'NULL'`.
- C. `tanggal_selesai != NULL`.
- D. `tanggal_selesai IS NULL`.
- E. `tanggal_selesai = 0` untuk semua tipe data.

### Soal 075

**Topik:** Metadata indikator · **Tingkat:** Dasar

Dua laporan memakai kolom jumlah_penduduk, tetapi satu menghitung penduduk terdaftar dan satu penduduk berdomisili pada periode berbeda. Langkah awal rekonsiliasi paling tepat adalah …

- A. Menyamakan definisi, cakupan, periode, serta metadata indikator.
- B. Mengambil angka yang paling besar.
- C. Mengganti semua format berkas ke PDF.
- D. Menyamakan warna grafik.
- E. Merata-ratakan kedua angka tanpa analisis.

### Soal 076

**Topik:** Grain agregasi · **Tingkat:** Menengah

Tabel permohonan memiliki tiga lampiran untuk satu permohonan. Setelah JOIN ke lampiran, `COUNT(*)` dianggap jumlah permohonan dan menjadi terlalu besar. Akar masalahnya adalah …

- A. Semua JOIN selalu salah.
- B. Primary key pasti rusak.
- C. Database memerlukan restart.
- D. Format tanggal tidak sama.
- E. Grain hasil JOIN menjadi per pasangan permohonan-lampiran, bukan per permohonan.

### Soal 077

**Topik:** Normalisasi · **Tingkat:** Menengah

Tabel detail permohonan mengulang nama unit pada ribuan baris; perubahan nama menyebabkan ketidakkonsistenan. Perbaikan model yang tepat adalah …

- A. Menambah variasi penulisan nama unit
- B. Menyimpan seluruh data dalam satu kolom teks
- C. Menyalin tabel setiap hari sebagai solusi model
- D. Memisahkan entitas unit dan mereferensikannya dengan kunci
- E. Menghapus semua identitas unit

### Soal 078

**Topik:** Kardinalitas · **Tingkat:** Menengah

Satu permohonan dapat memiliki banyak reviewer dan satu reviewer menangani banyak permohonan. Model relasional paling sesuai adalah …

- A. Membatasi reviewer menjadi satu tanpa kebutuhan bisnis
- B. Menghapus primary key pada kedua entitas
- C. Tabel penghubung penugasan yang mereferensikan permohonan dan reviewer
- D. Menyalin semua kolom permohonan ke tabel reviewer
- E. Satu kolom reviewer berisi daftar dipisah koma

### Soal 079

**Topik:** Constraint nilai · **Tingkat:** Analitis

Kolom jumlah harus terisi dan bernilai lebih dari nol. Pada SQL, kombinasi constraint paling tepat adalah …

- A. DEFAULT 1 saja menjamin semua input valid
- B. PRIMARY KEY pada nama kolom lain saja
- C. NOT NULL dan CHECK (jumlah > 0)
- D. UNIQUE saja
- E. CHECK (jumlah > 0) saja selalu menolak NULL

### Soal 080

**Topik:** Unique dan primary key · **Tingkat:** Dasar

Setiap transaksi perlu identitas yang unik dan tidak NULL. Constraint paling langsung adalah …

- A. PRIMARY KEY pada identitas transaksi
- B. ORDER BY identitas
- C. Indeks biasa nonunik
- D. DEFAULT NULL
- E. CHECK panjang nama operator

### Soal 081

**Topik:** DISTINCT · **Tingkat:** Dasar

Hasil query memuat nilai status: proses, proses, selesai, batal. Banyak baris dari SELECT DISTINCT status adalah …

- A. 4
- B. 1
- C. 3
- D. 0
- E. 2

### Soal 082

**Topik:** Agregasi NULL · **Tingkat:** Analitis

Kolom nilai berisi 10, NULL, dan 20. Hasil COUNT(*), COUNT(nilai), dan AVG(nilai) berturut-turut adalah …

- A. 3, 2, 10
- B. 3, 3, 10
- C. 2, 3, 30
- D. 3, 2, 15
- E. 2, 2, 15

### Soal 083

**Topik:** UNION ALL · **Tingkat:** Menengah

Dua sumber masing-masing menghasilkan ID (1,2) dan (2,3). Banyak baris setelah UNION ALL adalah …

- A. 4
- B. 0
- C. 3
- D. 2
- E. 1

### Soal 084

**Topik:** Rentang waktu · **Tingkat:** Analitis

Laporan PostgreSQL mengambil timestamp sepanjang Januari 2026. Predikat yang aman untuk semua pecahan detik adalah …

- A. waktu < DATE '2026-01-01'
- B. waktu BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
- C. waktu = DATE '2026-01-31'
- D. waktu > DATE '2026-02-01'
- E. waktu >= DATE '2026-01-01' AND waktu < DATE '2026-02-01'

### Soal 085

**Topik:** Anti join · **Tingkat:** Menengah

Query ingin menampilkan unit yang tidak memiliki permohonan. Pendekatan yang paling jelas adalah …

- A. COUNT(*) tanpa GROUP BY
- B. LIMIT 0
- C. NOT EXISTS dengan korelasi permohonan.unit_id = unit.id
- D. ORDER BY nama saja
- E. INNER JOIN tanpa filter

### Soal 086

**Topik:** Integrasi data · **Tingkat:** Menengah

ETL diminta menggabungkan data dengan kode unit berbeda antar sumber. Tahap desain yang diperlukan adalah …

- A. Pemetaan kode sumber ke referensi tujuan dan aturan penanganan nilai tidak cocok
- B. Menganggap semua angka yang sama berarti unit yang sama
- C. Menunda definisi data sampai laporan diterbitkan
- D. Menggabungkan berdasarkan urutan baris saja
- E. Menghapus seluruh baris tidak cocok tanpa catatan

### Soal 087

**Topik:** Data lineage · **Tingkat:** Menengah

Auditor menanyakan asal angka dalam dashboard dan transformasi yang membentuknya. Dokumentasi paling relevan adalah …

- A. Versi browser auditor
- B. Jumlah pengguna dashboard saja
- C. Daftar warna grafik
- D. Nama file logo
- E. Lineage dari sumber, transformasi, hingga indikator hasil

### Soal 088

**Topik:** Data warehouse · **Tingkat:** Menengah

Tabel fakta penjualan didefinisikan satu baris per item transaksi. Apa yang harus dijaga saat menambah dimensi?

- A. Semua ukuran dijumlahkan tanpa memeriksa satuan
- B. Grain fakta tetap jelas agar ukuran tidak dihitung berulang
- C. ID transaksi harus dihapus agar hemat ruang
- D. Semua dimensi harus disimpan sebagai gambar
- E. Setiap join harus memperbanyak jumlah fakta

### Soal 089

**Topik:** Slowly changing dimension · **Tingkat:** Analitis

Laporan perlu mempertahankan nama wilayah yang berlaku pada saat transaksi, sekaligus menyimpan perubahan berikutnya. Model yang mendukung adalah …

- A. Versi dimensi dengan masa berlaku dan referensi yang tepat dari fakta
- B. Selalu menimpa seluruh sejarah dengan nilai terbaru
- C. Menggabungkan semua versi tanpa tanggal
- D. Menyimpan nama hanya pada memori browser
- E. Menghapus setiap transaksi saat nama berubah

### Soal 090

**Topik:** Kualitas data · **Tingkat:** Menengah

Seluruh nomor telepon terisi tetapi banyak yang tidak sesuai format yang disepakati. Dimensi mutu yang paling langsung bermasalah adalah …

- A. Validitas
- B. Keunikan primary key saja
- C. Ketersediaan server saja
- D. Kelengkapan saja
- E. Ukuran penyimpanan

### Soal 091

**Topik:** Rekonsiliasi migrasi · **Tingkat:** Menengah

Jumlah baris sebelum dan sesudah migrasi sama. Kesimpulan yang tepat adalah …

- A. Tidak perlu memeriksa total nominal
- B. Migrasi pasti benar seluruhnya
- C. Pemeriksaan jumlah lolos, tetapi nilai, relasi, dan kelengkapan aturan tetap perlu diverifikasi
- D. Semua duplikasi pasti hilang
- E. Semua foreign key pasti valid

### Soal 092

**Topik:** Read Committed PostgreSQL · **Tingkat:** Analitis

Pada PostgreSQL Read Committed, dua SELECT berurutan dalam transaksi dapat melihat data berbeda jika transaksi lain mengomit perubahan. Penjelasannya adalah …

- A. Seluruh transaksi wajib memakai satu snapshot tetap
- B. Read Committed selalu membaca perubahan belum COMMIT
- C. SELECT kedua selalu gagal
- D. COMMIT transaksi lain tidak pernah terlihat
- E. Setiap pernyataan membaca snapshot yang relevan pada awal pernyataan tersebut

### Soal 093

**Topik:** Serialization retry · **Tingkat:** Analitis

Transaksi PostgreSQL Serializable gagal dengan serialization failure. Strategi aplikasi yang sesuai adalah …

- A. Mematikan constraint database
- B. Menganggap hasil sudah pasti COMMIT
- C. Membatalkan dan mengulang keseluruhan transaksi secara terkontrol bila aman
- D. Mengulang hanya pernyataan terakhir tanpa konteks
- E. Mengabaikan error dan melapor sukses

### Soal 094

**Topik:** Lost update · **Tingkat:** Analitis

Dua proses membaca stok 10 lalu masing-masing menulis 9. Hasil akhir 9 padahal dua pengurangan semestinya menjadi 8. Jenis masalahnya adalah …

- A. Kompresi tanpa kehilangan
- B. Normalisasi berlebihan
- C. Pemetaan metadata
- D. LEFT JOIN tanpa pasangan
- E. Lost update akibat pola baca lalu tulis tanpa pengendalian konkurensi

### Soal 095

**Topik:** Deadlock · **Tingkat:** Menengah

Dua transaksi mengunci baris A dan B dengan urutan terbalik. Pencegahan pola deadlock yang umum adalah …

- A. Mengakses objek bersama dalam urutan konsisten dan menjaga transaksi singkat
- B. Mengunci seluruh database untuk semua permintaan
- C. Menambah waktu tunggu tanpa memperbaiki urutan
- D. Menghapus seluruh indeks secara otomatis
- E. Menonaktifkan semua transaksi

### Soal 096

**Topik:** EXPLAIN ANALYZE · **Tingkat:** Analitis

Perbedaan penting EXPLAIN ANALYZE dibanding EXPLAIN biasa pada PostgreSQL adalah …

- A. Keduanya selalu tidak mengeksekusi pernyataan
- B. ANALYZE benar-benar menjalankan pernyataan untuk memperoleh statistik aktual
- C. EXPLAIN biasa selalu menghapus tabel
- D. ANALYZE menjamin tidak ada efek samping penulisan
- E. ANALYZE hanya mengubah warna output

### Soal 097

**Topik:** Rencana query · **Tingkat:** Menengah

EXPLAIN memilih sequential scan pada tabel kecil. Kesimpulan paling tepat adalah …

- A. SQL harus diganti bahasa lain
- B. Seluruh query harus dipaksa index scan
- C. Indeks pasti rusak
- D. Bisa wajar; nilai biaya dan ukuran data sebelum memaksa indeks
- E. Database pasti tidak mendukung indeks

### Soal 098

**Topik:** Pagination · **Tingkat:** Menengah

Laporan halaman berikutnya dapat berisi baris ganda ketika data baru masuk. Langkah desain penting adalah …

- A. Memakai urutan acak untuk semua halaman
- B. Menghapus ORDER BY agar cepat
- C. Menganggap LIMIT selalu memberi urutan stabil
- D. Memakai urutan deterministik dan strategi pagination yang sesuai perubahan data
- E. Menaikkan ukuran font

### Soal 099

**Topik:** SQL dump · **Tingkat:** Menengah

pg_dump satu database selesai. Hal yang masih perlu diperiksa dalam rencana pemulihan adalah …

- A. Dump otomatis membuktikan RTO tercapai
- B. Restore tidak memerlukan pengujian
- C. Peran global, konfigurasi, dependensi, dan langkah restore yang mungkin di luar dump tersebut
- D. Semua akun cluster pasti ikut di satu dump database
- E. File dump tidak perlu dilindungi

### Soal 100

**Topik:** Retensi data · **Tingkat:** Menengah

Data pribadi tidak lagi diperlukan untuk tujuan layanan, tetapi ada kewajiban retensi yang belum diperiksa. Keputusan yang tepat adalah …

- A. Membagikan data ke vendor agar tak perlu disimpan
- B. Menghapus semua data langsung tanpa pemeriksaan
- C. Menyimpan selamanya karena disk murah
- D. Menetapkan tindakan berdasarkan tujuan, kewajiban retensi, otorisasi, dan kebijakan yang berlaku
- E. Menghapus audit trail sebagai satu-satunya langkah

### Soal 101

**Topik:** Deduplication · **Tingkat:** Menengah

Dua pemohon memiliki nama sama, tetapi identitas resmi berbeda. Aturan deduplikasi terbaik adalah …

- A. Menentukan kunci dan kriteria identitas yang disepakati sebelum menggabungkan
- B. Memilih data yang terakhir dibuka
- C. Menyamakan semua identitas berbeda
- D. Selalu menggabungkan berdasarkan nama sama
- E. Menghapus salah satu secara acak

### Soal 102

**Topik:** Idempotensi impor · **Tingkat:** Menengah

Berkas transaksi dapat dikirim ulang. Agar satu transaksi bisnis tidak dimasukkan dua kali, kontrol paling tepat adalah …

- A. Menonaktifkan unique constraint agar cepat
- B. Mengandalkan operator mengingat semua file
- C. Identitas bisnis unik dan proses impor idempoten dengan pencatatan hasil
- D. Menghapus seluruh isi tabel sebelum setiap impor
- E. Mengganti nama file setiap retry
