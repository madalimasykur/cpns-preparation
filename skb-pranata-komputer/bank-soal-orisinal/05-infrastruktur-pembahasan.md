# Infrastruktur TI Kunci dan pembahasan

[Indeks bank](README.md) | [Kembali ke soal](05-infrastruktur-soal.md)

Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.

### Pembahasan 137

**Jawaban A — 62.**

Bit host `32 − 26 = 6`, sehingga `2^6 = 64` alamat. Dikurangi network dan broadcast menjadi 62 host. Aturan tersebut memakai asumsi subnet konvensional soal, bukan semua jenis subnet/cloud. **Pelajari:** IPv4 CIDR.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 33.

### Pembahasan 138

**Jawaban E — 192.168.10.65.**

Blok `/26` berukuran 64. Alamat .70 berada pada .64–.127: .64 network, .127 broadcast, host .65–.126. Maka .65 memenuhi. .1 dan .129 ada di subnet lain. **Pelajari:** subnet dan gateway.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 34.

### Pembahasan 139

**Jawaban C — Resolver dan record DNS terkait.**

Kegagalan resolusi merupakan bukti untuk memeriksa resolver/record DNS. Port ke IP yang berhasil tidak membuktikan seluruh HTTPS atau fungsi bisnis sehat, tetapi mengarahkan hipotesis awal. **Pelajari:** diagnosis berlapis.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 35.

### Pembahasan 140

**Jawaban B — Pemilik baca/tulis, grup baca, pengguna lain tanpa izin.**

Baca=4, tulis=2, eksekusi=1. Pemilik 6=4+2; grup 4=baca; lainnya 0. Tidak ada bit eksekusi. **Pelajari:** permission Linux; hasil akses juga dapat dipengaruhi ACL dan konteks sistem.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 36.

### Pembahasan 141

**Jawaban D — Inter-VLAN routing beserta aturan akses yang diperlukan.**

Komunikasi antar-VLAN berbeda membutuhkan routing. Perangkat pada soal sudah mendukung Layer 3 sehingga fungsi itu dapat dikonfigurasi, dengan kebijakan akses tetap diterapkan. Menonaktifkan kontrol bukan syarat routing. **Rujukan:** T10; pelajari inter-VLAN routing.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 37.

### Pembahasan 142

**Jawaban A — Memeriksa konektivitas dari sumber aplikasi ke host/port database dan log aturan firewall.**

Uji jalur sumber aplikasi ke tujuan/port sebenarnya dan periksa bukti aturan firewall. Ini menguji hipotesis perubahan aturan. Membuka semua port memperluas akses tanpa memperjelas sebab. **Pelajari:** troubleshooting berbasis bukti.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 38.

### Pembahasan 143

**Jawaban E — Menelaah kapasitas penyimpanan, pola I/O, dan query penyebab beban sebelum memilih perbaikan.**

Bukti menunjuk penyimpanan atau beban I/O. Tinjau kapasitas, pola I/O, dan query sebelum memilih optimasi/perangkat. CPU rendah bukan alasan menambah worker; cloud atau NVMe juga harus sesuai kebutuhan. **Pelajari:** capacity management.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 39.

### Pembahasan 144

**Jawaban C — Kegagalan host fisik dapat menghentikan kedua VM.**

Kedua VM berbagi failure domain host. Kegagalan host dapat menghentikan keduanya. Redundansi aplikasi tidak otomatis memberi redundansi fisik/lokasi ataupun menggantikan backup. **Pelajari:** high availability dan kegagalan bersama.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 40.

### Pembahasan 145

**Jawaban A — /26**

/26 memberi 64 alamat dengan 62 host konvensional; /27 hanya 30 host. Pilih blok terkecil yang memenuhi kebutuhan, tanpa menerapkan rumus itu ke pengecualian /31 atau aturan cloud khusus.

**Rujukan konsep:** T11, N10. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 146

**Jawaban C — 10.20.30.159**

Blok /27 berisi 32 alamat. Mulai .128 hingga .159, sehingga .159 broadcast dan rentang host .129–.158. .160 merupakan awal blok berikutnya.

**Rujukan konsep:** T11, N10. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 147

**Jawaban A — 8**

Tambahan tiga bit prefix menghasilkan 2^3=8 subnet. Jangan tertukar dengan jumlah alamat tiap subnet, yang bernilai 32 sebelum reservasi host konvensional.

**Rujukan konsep:** T11, N10. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 148

**Jawaban E — 172.20.5.7**

Blok privat 172.16.0.0/12 mencakup 172.16 sampai 172.31. Alamat 172.32 di luar rentang tersebut; status privat tidak otomatis berarti jaringan sudah aman.

**Rujukan konsep:** N11. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 149

**Jawaban C — 10.2.0.0/16**

Prefix /16 paling spesifik di antara rute cocok yang diberikan. Default digunakan bila tidak ada rute lebih spesifik; panjang teks bukan dasar pemilihan.

**Rujukan konsep:** T11. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 150

**Jawaban C — TTL dan perilaku cache resolver/klien**

Cache dapat menyimpan jawaban selama masa berlakunya. Periksa record otoritatif dan jalur resolver; perubahan DNS tidak selalu langsung terlihat pada semua klien.

**Rujukan konsep:** N12. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 151

**Jawaban B — Opsi gateway pada scope DHCP yang melayani klien**

DHCP dapat mendistribusikan konfigurasi jaringan selain alamat IP. Scope dan opsi yang salah dapat memberi gateway keliru meskipun pemberian alamat berhasil.

**Rujukan konsep:** L21, N10. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 152

**Jawaban C — Memetakan alamat IPv4 tetangga ke alamat link layer untuk pengiriman lokal**

ARP membantu resolusi tujuan link lokal, termasuk gateway ketika tujuan IP berada di luar subnet. DNS memetakan nama; ARP bukan mekanisme enkripsi atau routing antarsubnet.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 153

**Jawaban B — TCP**

TCP menyediakan stream andal dan berurutan. UDP dapat dipakai protokol aplikasi yang menambahkan mekanisme sendiri, tetapi kondisi soal meminta fasilitas transport tersebut secara langsung.

**Rujukan konsep:** N13. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 154

**Jawaban E — Apakah service listening pada alamat/port yang benar atau ada penolakan aktif**

Ping hanya menunjukkan respons ICMP. Connection refused mengarahkan pemeriksaan listener atau penolakan aktif; jangan menyimpulkan kesehatan aplikasi dari ICMP saja.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 155

**Jawaban C — Memasang sertifikat dan konfigurasi endpoint yang cocok dengan nama layanan**

Verifikasi nama membantu memastikan endpoint yang dimaksud. Atasi sertifikat atau konfigurasi penyajian, bukan meniadakan verifikasi yang diperlukan untuk autentikasi endpoint.

**Rujukan konsep:** L22, N14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 156

**Jawaban A — Menerjemahkan alamat dan bila diperlukan port antara domain alamat**

NAT berkaitan translasi alamat, bukan otomatis kontrol identitas atau enkripsi. Pengamanan tetap memerlukan kebijakan akses dan kontrol lain sesuai kebutuhan.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 157

**Jawaban C — Domain broadcast Layer 2**

VLAN membagi segmen Layer 2; komunikasi antarsemen memerlukan desain routing dan kebijakan. Segmentasi tidak otomatis menegakkan semua batas otorisasi aplikasi.

**Rujukan konsep:** T10. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 158

**Jawaban D — MTU jalur dan mekanisme penanganan paket terlalu besar**

Tunnel menambah overhead dan dapat mengurangi ukuran paket efektif. Masalah ukuran memerlukan pemeriksaan MTU dan umpan balik jalur, bukan mengasumsikan bandwidth saja kurang.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 159

**Jawaban B — Transaksi dengan banyak pertukaran berurutan tetap dapat lambat**

Bandwidth mengukur laju kapasitas, latency waktu perjalanan. Banyak langkah bolak-balik dapat memperbesar waktu total meskipun transfer bulk cukup cepat.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 160

**Jawaban E — Merancang pemeriksaan readiness yang mewakili kemampuan melayani tanpa membebani berlebihan**

Readiness perlu cukup representatif tetapi aman dan murah. Menguji semua operasi berat terus-menerus juga dapat memperburuk beban atau menimbulkan efek samping.

**Rujukan konsep:** L21, N07. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 161

**Jawaban B — Menjalankannya melalui pengelola service dengan konfigurasi lifecycle dan log**

Pengelola service membantu lifecycle terpisah dari sesi interaktif, restart sesuai kebijakan, dan pencatatan. Pengguna akhir tidak perlu hak berlebih untuk menjaga aplikasi tetap berjalan.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 162

**Jawaban D — Proses masih membuka file yang sudah dihapus sehingga ruang belum dilepas**

Pada sistem Unix, file terbuka dapat tetap memakai ruang sampai referensi terakhir dilepas. Periksa penggunaan, file terbuka, dan inode; jangan langsung menghapus data lain tanpa diagnosis.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 163

**Jawaban D — Sangat banyak file kecil menggunakan entri inode yang tersedia**

Kapasitas filesystem tidak hanya jumlah byte. Banyak file kecil dapat menghabiskan inode sehingga ruang data tersisa tidak cukup untuk membuat objek baru.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 164

**Jawaban B — RAID tidak menggantikan backup terhadap penghapusan logis atau korupsi yang ikut tersalin**

Redundansi disk menangani kelas kegagalan tertentu. Kesalahan logis dapat berlaku pada seluruh array; backup dan uji pemulihan melayani kebutuhan berbeda.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 165

**Jawaban B — Proses dapat dihentikan karena batas memori sesuai mekanisme runtime/kernel**

Batas resource bukan janji alokasi tanpa batas. Konfigurasi aplikasi, beban, dan pemantauan harus selaras; detail terminasi bergantung platform dan pengaturannya.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 166

**Jawaban B — Memakai image versi/digest tertentu dan konfigurasi terkelola**

Artefak yang dapat diidentifikasi membantu penelusuran dan rollback. Versi saja perlu tata kelola; perubahan manual atau tag yang berubah mempersulit pembuktian apa yang dijalankan.

**Rujukan konsep:** L20, L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 167

**Jawaban B — Sinkronisasi waktu dan pencatatan zona waktu yang konsisten**

Waktu yang selaras membantu menyusun urutan kejadian lintas sistem. Zona waktu dan sumber waktu perlu jelas; menghilangkan timestamp mengurangi nilai diagnosis.

**Rujukan konsep:** L21, N06. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 168

**Jawaban E — Mekanisme kepemilikan aktif dan fencing yang sesuai desain**

Failover perlu menjaga single writer bila modelnya mensyaratkan demikian. Tanpa koordinasi/fencing, partisi jaringan dapat memicu split brain dan konflik data.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 169

**Jawaban C — Mengukur pola IO, throughput, latency, kapasitas, dan biaya sebelum memilih media**

Pilihan media mengikuti bottleneck dan sasaran layanan. Throughput, latency, keandalan, serta biaya harus dinilai bersama; teknologi cepat tidak otomatis memberi manfaat sebanding.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 170

**Jawaban E — 200 Mbps**

90 × 10^9 byte × 8 / 3.600 detik = 200 × 10^6 bit/detik. Angka operasional perlu cadangan overhead dan variasi throughput; soal sengaja mengabaikannya.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.
