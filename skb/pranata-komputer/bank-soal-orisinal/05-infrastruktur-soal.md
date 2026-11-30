# Infrastruktur TI Soal

[Indeks bank](README.md) | [Kunci dan pembahasan](05-infrastruktur-pembahasan.md)

Pilih satu jawaban terbaik A–E berdasarkan kondisi soal. Batas kondisi yang ditulis mengungguli asumsi tambahan. Skor mandiri benar 1, salah/kosong 0.

### Soal 137

**Topik:** Host IPv4 · **Tingkat:** Dasar

Pada subnet IPv4 konvensional `/26`, dengan alamat network dan broadcast tidak digunakan host, jumlah host yang tersedia adalah …

- A. 62.
- B. 64.
- C. 126.
- D. 30.
- E. 254.

### Soal 138

**Topik:** Gateway subnet · **Tingkat:** Menengah

Sebuah klien memakai `192.168.10.70/26`. Gateway harus berada dalam subnet yang sama. Pilihan yang memenuhi adalah …

- A. 192.168.10.1.
- B. 192.168.10.63.
- C. 192.168.10.127.
- D. 192.168.10.129.
- E. 192.168.10.65.

### Soal 139

**Topik:** Diagnosis DNS · **Tingkat:** Dasar

Akses HTTPS melalui nama layanan gagal. Pengujian koneksi ke IP tujuan pada port layanan berhasil, tetapi query DNS klien tidak menghasilkan alamat. Komponen pertama yang diperiksa adalah …

- A. Query agregasi laporan.
- B. Format gambar pada situs.
- C. Resolver dan record DNS terkait.
- D. Normalisasi tabel pengguna.
- E. Jumlah CPU database.

### Soal 140

**Topik:** Permission Linux · **Tingkat:** Dasar

File Linux memiliki mode `640`. Interpretasi izin yang tepat adalah …

- A. Semua orang dapat membaca dan menulis.
- B. Pemilik baca/tulis, grup baca, pengguna lain tanpa izin.
- C. Pemilik eksekusi saja, grup tulis saja.
- D. Pemilik baca, grup baca/tulis, lainnya eksekusi.
- E. Semua orang memiliki izin eksekusi.

### Soal 141

**Topik:** Inter VLAN · **Tingkat:** Dasar

Sebuah switch yang sudah mendukung Layer 3 akan dipakai menghubungkan dua VLAN yang berbeda. Fungsi yang perlu dikonfigurasi adalah …

- A. Penggantian DNS menjadi alamat broadcast.
- B. Penggabungan semua alamat menjadi IP yang sama.
- C. Menonaktifkan seluruh access control.
- D. Inter-VLAN routing beserta aturan akses yang diperlukan.
- E. Mengubah seluruh kabel menjadi USB.

### Soal 142

**Topik:** Firewall · **Tingkat:** Dasar

Setelah perubahan firewall, aplikasi tidak dapat menghubungi database. Pemeriksaan yang paling terarah adalah …

- A. Memeriksa konektivitas dari sumber aplikasi ke host/port database dan log aturan firewall.
- B. Membuka semua port untuk seluruh internet secara permanen.
- C. Menghapus tabel database.
- D. Mengganti framework aplikasi tanpa bukti.
- E. Mengubah password semua pengguna akhir.

### Soal 143

**Topik:** Kapasitas IO · **Tingkat:** Dasar

Waktu respons database meningkat. CPU rendah, antrean I/O dan latensi disk meningkat, serta ruang bebas menipis. Langkah paling relevan adalah …

- A. Mengganti layar administrator.
- B. Menambah jumlah worker tanpa pengukuran.
- C. Menyimpulkan DNS rusak.
- D. Menurunkan pengamanan akses.
- E. Menelaah kapasitas penyimpanan, pola I/O, dan query penyebab beban sebelum memilih perbaikan.

### Soal 144

**Topik:** Failure domain · **Tingkat:** Dasar

Dua virtual machine untuk aplikasi cadangan ditempatkan pada satu host fisik. Risiko kegagalan bersama yang tetap ada adalah …

- A. Setiap VM selalu memakai sistem operasi berbeda.
- B. Kedua VM tidak dapat berkomunikasi lewat jaringan.
- C. Kegagalan host fisik dapat menghentikan kedua VM.
- D. Virtualisasi meniadakan seluruh kebutuhan backup.
- E. Redundansi aplikasi otomatis menjamin lokasi cadangan.

### Soal 145

**Topik:** VLSM kebutuhan host · **Tingkat:** Menengah

Satu subnet IPv4 konvensional harus menampung sekurangnya 50 host. Prefix terkecil kapasitasnya yang memenuhi adalah …

- A. /26
- B. /28
- C. /29
- D. /27
- E. /30

### Soal 146

**Topik:** Broadcast IPv4 · **Tingkat:** Menengah

Alamat broadcast subnet 10.20.30.128/27 adalah …

- A. 10.20.30.160
- B. 10.20.30.255
- C. 10.20.30.159
- D. 10.20.30.191
- E. 10.20.30.127

### Soal 147

**Topik:** Pembagian subnet · **Tingkat:** Menengah

Jaringan /24 dibagi menjadi subnet /27 berukuran sama. Jumlah subnet yang terbentuk adalah …

- A. 8
- B. 16
- C. 4
- D. 32
- E. 2

### Soal 148

**Topik:** Alamat privat · **Tingkat:** Dasar

Alamat yang berada pada blok IPv4 privat RFC 1918 adalah …

- A. 8.8.8.8
- B. 172.32.5.7
- C. 1.1.1.1
- D. 11.0.0.1
- E. 172.20.5.7

### Soal 149

**Topik:** Route terpanjang · **Tingkat:** Analitis

Tabel routing memiliki rute 10.0.0.0/8, 10.2.0.0/16, dan default. Paket ke 10.2.3.4 memilih rute mana menurut longest prefix match?

- A. Rute dengan teks paling pendek
- B. Default selalu
- C. 10.2.0.0/16
- D. Semua rute dikirim bersamaan
- E. 10.0.0.0/8

### Soal 150

**Topik:** DNS TTL · **Tingkat:** Menengah

Record DNS diubah, tetapi sebagian klien masih memakai jawaban lama dari cache. Faktor yang perlu diperiksa adalah …

- A. Ukuran font situs
- B. Warna terminal server
- C. TTL dan perilaku cache resolver/klien
- D. Jumlah baris HTML
- E. Normalisasi database

### Soal 151

**Topik:** DHCP · **Tingkat:** Menengah

Komputer mendapat alamat otomatis tetapi gateway yang diberikan salah. Komponen konfigurasi yang paling langsung diperiksa adalah …

- A. Waktu kompilasi aplikasi
- B. Opsi gateway pada scope DHCP yang melayani klien
- C. Metadata tabel laporan
- D. Ukuran file gambar
- E. Primary key database

### Soal 152

**Topik:** ARP · **Tingkat:** Dasar

Pada jaringan IPv4 Ethernet lokal, ARP terutama digunakan untuk …

- A. Mengenkripsi seluruh HTTP
- B. Menyediakan kapasitas disk virtual
- C. Memetakan alamat IPv4 tetangga ke alamat link layer untuk pengiriman lokal
- D. Menyusun indeks database
- E. Memetakan nama domain publik ke URL

### Soal 153

**Topik:** TCP UDP · **Tingkat:** Dasar

Aplikasi memerlukan stream byte berurutan dengan mekanisme retransmisi pada lapisan transport. Pilihan yang sesuai adalah …

- A. ARP
- B. TCP
- C. ICMP saja
- D. DNS sebagai transport
- E. UDP tanpa protokol tambahan

### Soal 154

**Topik:** Port dan proses · **Tingkat:** Menengah

Host merespons ping tetapi koneksi TCP port aplikasi ditolak. Hipotesis yang paling langsung diuji adalah …

- A. Seluruh jaringan pasti putus
- B. Semua tabel database pasti hilang
- C. Nama domain pasti salah
- D. CPU pasti terlalu panas
- E. Apakah service listening pada alamat/port yang benar atau ada penolakan aktif

### Soal 155

**Topik:** TLS sertifikat · **Tingkat:** Menengah

Browser menolak koneksi karena nama host tidak cocok dengan sertifikat. Perbaikan tepat adalah …

- A. Menghapus DNS seluruh instansi
- B. Mengganti HTTP status menjadi 200
- C. Memasang sertifikat dan konfigurasi endpoint yang cocok dengan nama layanan
- D. Menyuruh semua pengguna mematikan verifikasi permanen
- E. Menaikkan ukuran cache gambar

### Soal 156

**Topik:** NAT · **Tingkat:** Dasar

Fungsi utama NAT pada skenario IPv4 yang umum adalah …

- A. Menerjemahkan alamat dan bila diperlukan port antara domain alamat
- B. Mengganti seluruh fungsi DNS
- C. Mengenkripsi isi semua paket
- D. Menjamin aplikasi bebas kerentanan
- E. Membuktikan identitas setiap pengguna

### Soal 157

**Topik:** VLAN versus subnet · **Tingkat:** Menengah

VLAN paling langsung memisahkan …

- A. Semua lokasi geografis menjadi satu
- B. Seluruh aplikasi menjadi container
- C. Domain broadcast Layer 2
- D. Semua risiko keamanan tanpa aturan tambahan
- E. Setiap proses database secara otomatis

### Soal 158

**Topik:** MTU · **Tingkat:** Analitis

Koneksi kecil berhasil, tetapi paket besar gagal pada jalur tunnel dengan MTU lebih kecil. Area diagnosis yang relevan adalah …

- A. Versi spreadsheet pengguna
- B. Warna kabel patch
- C. Judul halaman web
- D. MTU jalur dan mekanisme penanganan paket terlalu besar
- E. Foreign key database

### Soal 159

**Topik:** Bandwidth dan latency · **Tingkat:** Menengah

Jalur berbandwidth besar tetap memiliki round trip latency tinggi. Implikasi yang tepat adalah …

- A. Menambah ukuran file selalu menurunkan RTT
- B. Transaksi dengan banyak pertukaran berurutan tetap dapat lambat
- C. Latensi dan bandwidth selalu identik
- D. Bandwidth besar menjamin semua transaksi cepat
- E. Latensi hanya memengaruhi gambar

### Soal 160

**Topik:** Load balancer health · **Tingkat:** Menengah

Health check hanya memeriksa port terbuka, padahal aplikasi tidak dapat menjalankan fungsi kritis. Perbaikan paling tepat adalah …

- A. Menganggap port terbuka membuktikan semua fungsi
- B. Memeriksa ukuran logo saja
- C. Selalu memanggil operasi tulis produksi dari health check
- D. Menghapus pemeriksaan sepenuhnya
- E. Merancang pemeriksaan readiness yang mewakili kemampuan melayani tanpa membebani berlebihan

### Soal 161

**Topik:** Proses dan service · **Tingkat:** Menengah

Proses aplikasi berhenti sesudah operator logout karena dijalankan langsung di terminal. Pendekatan operasi yang sesuai adalah …

- A. Membiarkan terminal admin terbuka selamanya
- B. Menjalankannya melalui pengelola service dengan konfigurasi lifecycle dan log
- C. Memberikan akses root ke semua pengguna
- D. Menghapus seluruh file log
- E. Memulai ulang seluruh host setiap menit

### Soal 162

**Topik:** Filesystem penuh · **Tingkat:** Analitis

Filesystem penuh walaupun file log besar sudah dihapus. Salah satu kemungkinan yang perlu diperiksa adalah …

- A. DNS menyimpan file terhapus
- B. Primary key otomatis memakai seluruh RAM
- C. File dihapus selalu langsung melepaskan ruang dalam semua kondisi
- D. Proses masih membuka file yang sudah dihapus sehingga ruang belum dilepas
- E. Semua inode pasti tersedia tanpa perlu diperiksa

### Soal 163

**Topik:** Inode · **Tingkat:** Menengah

Disk masih punya ruang byte tetapi pembuatan file kecil baru gagal karena inode habis. Penyebab paling mungkin adalah …

- A. DNS memiliki TTL tinggi
- B. TLS telah kedaluwarsa
- C. Semua file pasti terlalu besar
- D. Sangat banyak file kecil menggunakan entri inode yang tersedia
- E. CPU terlalu banyak core

### Soal 164

**Topik:** RAID dan backup · **Tingkat:** Menengah

RAID menjaga layanan saat satu disk gagal pada konfigurasi tertentu. Pernyataan yang tepat adalah …

- A. RAID menjamin pemulihan seluruh versi data
- B. RAID tidak menggantikan backup terhadap penghapusan logis atau korupsi yang ikut tersalin
- C. RAID berarti tidak perlu uji restore
- D. RAID melindungi dari semua ransomware
- E. RAID selalu menyimpan salinan di lokasi berbeda

### Soal 165

**Topik:** Container resource · **Tingkat:** Menengah

Container dibatasi memori 512 MiB tetapi alokasi aplikasi melampaui batas. Dampak yang mungkin adalah …

- A. Container pasti memperbesar disk
- B. Proses dapat dihentikan karena batas memori sesuai mekanisme runtime/kernel
- C. Semua request otomatis dialihkan ke database
- D. DNS mengubah alamat container
- E. Host otomatis menyediakan memori tak terbatas

### Soal 166

**Topik:** Immutable image · **Tingkat:** Menengah

Praktik yang membantu deployment dapat direproduksi adalah …

- A. Mengandalkan cache laptop operator saja
- B. Memakai image versi/digest tertentu dan konfigurasi terkelola
- C. Mengedit file produksi manual tanpa catatan
- D. Membangun dari dependensi bebas versi setiap restart
- E. Memakai tag mutable tanpa mencatat artefak aktual

### Soal 167

**Topik:** Waktu sistem · **Tingkat:** Menengah

Log antarlayanan sulit dikorelasikan karena jam host berbeda beberapa menit. Kontrol yang paling membantu adalah …

- A. Menghapus timestamp dari semua log
- B. Sinkronisasi waktu dan pencatatan zona waktu yang konsisten
- C. Menaikkan resolusi monitor
- D. Mengubah nama file tiap detik
- E. Mematikan seluruh pengumpulan log

### Soal 168

**Topik:** Active passive · **Tingkat:** Analitis

Cluster memakai satu node aktif dan satu standby. Sebelum failover, hal penting untuk mencegah dua penulis bersamaan adalah …

- A. Menyamakan nama host kedua node
- B. Membiarkan kedua node menulis tanpa koordinasi
- C. Menghapus semua lock secara manual setiap menit
- D. Menurunkan TTL gambar
- E. Mekanisme kepemilikan aktif dan fencing yang sesuai desain

### Soal 169

**Topik:** Pemilihan penyimpanan · **Tingkat:** Menengah

Beban laporan dominan sequential read besar; usulan NVMe mahal diajukan tanpa pengukuran. Langkah evaluasi yang tepat adalah …

- A. Menambah jumlah VLAN sebagai perbaikan IO
- B. Selalu memilih media dengan harga tertinggi
- C. Mengukur pola IO, throughput, latency, kapasitas, dan biaya sebelum memilih media
- D. Menganggap semua SSD memenuhi semua kebutuhan
- E. Menghapus database agar query cepat

### Soal 170

**Topik:** Backup bandwidth · **Tingkat:** Analitis

Backup 90 GB harus ditransfer dalam 1 jam. Dengan satuan desimal dan tanpa overhead, bandwidth rata-rata minimum adalah …

- A. 2 Mbps
- B. 720 Mbps
- C. 20 Mbps
- D. 25 Mbps
- E. 200 Mbps
