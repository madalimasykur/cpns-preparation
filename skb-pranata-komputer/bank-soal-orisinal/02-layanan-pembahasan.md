# Manajemen Layanan TI Kunci dan pembahasan

[Indeks bank](README.md) | [Kembali ke soal](02-layanan-soal.md)

Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.

### Pembahasan 035

**Jawaban E — Memulihkan layanan melalui prosedur tersebut sambil mencatat dan mengomunikasikan insiden.**

Dalam soal, prosedur pemulihan sudah diuji dan disetujui. Jalankan sesuai kewenangan sambil mencatat serta mengomunikasikan insiden. Pencarian akar sebab dapat berlangsung paralel atau setelah pemulihan; menunggu laporan lengkap memperpanjang gangguan. **Pelajari:** pemulihan incident management.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 9.

### Pembahasan 036

**Jawaban B — Problem management.**

Restart mungkin memulihkan sementara. Gangguan berulang memerlukan analisis sebab serta pencegahan melalui problem management. Request fulfilment menangani permintaan layanan, bukan nama proses investigasi tersebut. **Pelajari:** incident versus problem.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 10.

### Pembahasan 037

**Jawaban C — SLI = persentase permintaan sukses terukur; SLO = targetnya; SLA = kesepakatan layanan.**

SLI adalah pengukuran; SLO targetnya; SLA kesepakatan layanan. Persentase keberhasilan harus memiliki definisi periode dan sumber data. Opsi lain menukar makna atau menjadikannya perangkat. **Pelajari:** indikator, target, kesepakatan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 11.

### Pembahasan 038

**Jawaban D — 43,2 menit.**

Total waktu `30 × 24 × 60 = 43.200 menit`. Porsi downtime `0,1% = 0,001`, sehingga `43.200 × 0,001 = 43,2 menit`. Kesalahan opsi lain muncul dari salah faktor persen atau konversi waktu. **Pelajari:** availability dengan periode/pengecualian jelas.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 12.

### Pembahasan 039

**Jawaban A — Target pulih dalam 2 jam dan batas kehilangan data dalam waktu 15 menit.**

RTO membatasi target waktu pemulihan; RPO kehilangan data dalam satuan waktu. Target ini bukan jaminan dan bukan otomatis interval backup tertentu. Implementasi harus diuji. **Pelajari:** RTO/RPO; T8 sebagai pengayaan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 13.

### Pembahasan 040

**Jawaban E — Menguji kompatibilitas, menilai dampak, menyiapkan pemulihan, dan memperoleh persetujuan sesuai prosedur.**

Perubahan skema bisa memengaruhi beberapa versi aplikasi. Perlu uji, penilaian dampak, otorisasi, dan rencana pemulihan. Backup tanpa restore yang teruji belum membuktikan kesiapan. **Pelajari:** pengendalian perubahan dan kompatibilitas.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 14.

### Pembahasan 041

**Jawaban B — Configuration item beserta relasi layanan dan dependensinya.**

Relasi configuration item membantu menelusuri layanan terdampak oleh perubahan komponen. Inventaris harga/pemegang perangkat saja belum cukup. Password terbuka bukan isi CMDB yang aman. **Pelajari:** konfigurasi dan ketergantungan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 15.

### Pembahasan 042

**Jawaban C — Uji restore pada lingkungan terisolasi serta verifikasi integritas dan fungsi layanan.**

Restore dan validasi membuktikan backup dapat digunakan lebih kuat daripada status job. Uji juga memeriksa kelengkapan serta waktu pemulihan. Nama, ukuran, dan notifikasi bukan bukti integritas. **Pelajari:** recoverability; T8 sebagai pengayaan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 16.

### Pembahasan 043

**Jawaban C — Tujuan, kelayakan pengguna, cara meminta, persetujuan, waktu layanan, dan kanal dukungan**

Katalog menjelaskan layanan yang ditawarkan dan cara memperolehnya. Inventaris perangkat mendukung operasi tetapi tidak menggantikan informasi kebutuhan pengguna.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 044

**Jawaban D — Mendahulukan gangguan pengiriman seluruh loket sesuai matriks prioritas**

Jumlah pengguna terdampak, kritikalitas, dan batas waktu memberi dasar prioritas. Urutan masuk tetap berguna, tetapi tidak menggantikan impact/urgency pada layanan kritis.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 045

**Jawaban E — Service request**

Permintaan layanan standar berbeda dari gangguan tak terencana. Klasifikasi membantu memilih alur persetujuan dan pemenuhan yang tepat tanpa menaikkan semua permintaan menjadi insiden.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 046

**Jawaban C — Itu event yang perlu dinilai; belum otomatis menjadi insiden**

Event menandai keadaan yang diamati. Tindak lanjut preventif dapat diperlukan, tetapi status insiden bergantung pada definisi gangguan dan konteks layanan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 047

**Jawaban E — Gejala, kondisi, akar sebab yang diketahui, workaround, risiko, dan rencana perbaikan**

Workaround memulihkan sementara dan perlu batas penggunaan. Catatan yang dapat dicari membantu dukungan, tetapi tidak berarti akar sebab telah dihilangkan.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 048

**Jawaban E — Otorisasi darurat sesuai prosedur, uji proporsional, rencana pemulihan, dan review setelahnya**

Darurat dapat mengubah jalur dan kecepatan persetujuan, bukan menghapus akuntabilitas. Catat risiko dan hasil agar tindakan tetap dapat ditelusuri serta diperbaiki.

**Rujukan konsep:** L14, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 049

**Jawaban B — Memberi kriteria tindakan yang disepakati sebelum tekanan insiden**

Ambang yang jelas membantu keputusan konsisten berdasarkan dampak. Ia bukan jaminan bebas gangguan dan tetap memerlukan penanggung jawab serta verifikasi bahwa rollback layak.

**Rujukan konsep:** L14, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 050

**Jawaban E — Deployment dapat selesai sebelum fitur dirilis kepada pengguna**

Pemasangan komponen dan ketersediaan fitur merupakan peristiwa berbeda. Pemisahan membantu pengendalian paparan, tetapi tidak menghilangkan verifikasi dan komunikasi rilis.

**Rujukan konsep:** L14, L20. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 051

**Jawaban A — Baseline, target, pemilik tindakan, dan cara menilai hasil**

Perbaikan memerlukan bukti sebelum/sesudah untuk mengevaluasi hasil. Aktivitas yang banyak tidak cukup menunjukkan mutu layanan meningkat.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 052

**Jawaban E — Menetapkan pemilik review dan memperbarui atau menandai batas versi artikel**

Pengetahuan operasional memiliki masa berlaku dan konteks. Review berbasis perubahan atau jadwal mencegah instruksi lama memicu gangguan baru.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 053

**Jawaban E — 98,01 persen**

Untuk komponen seri independen, kalikan 0,99 × 0,99 = 0,9801. Rata-rata tidak sesuai karena kedua komponen harus tersedia; asumsi independensi wajib disebutkan.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 054

**Jawaban B — 99,75 persen**

Permintaan sukses 49.875; 49.875/50.000 × 100 = 99,75 persen. 0,25 persen adalah failure rate, bukan success rate.

**Rujukan konsep:** L14, N08. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 055

**Jawaban A — 1.000 permintaan**

Porsi yang tidak sukses boleh mencapai 0,5 persen menurut target latihan. 0,005 × 200.000 = 1.000; ini anggaran SLO, bukan izin mengabaikan insiden.

**Rujukan konsep:** N08. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 056

**Jawaban C — 3 kali**

Anggaran rata-rata 1.000/10=100 per hari. Pemakaian 300/100=3 kali laju yang direncanakan; bukan berarti anggaran total otomatis sudah habis.

**Rujukan konsep:** N08. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 057

**Jawaban B — Keberhasilan alur kirim formulir dari batas pengguna yang disepakati**

Indikator layanan sebaiknya mencerminkan pengalaman pengguna. Ping menguji bagian jaringan, bukan seluruh transaksi aplikasi dan dependensinya.

**Rujukan konsep:** N07. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 058

**Jawaban E — Latency, traffic, errors, saturation**

Empat sinyal memberi gambaran waktu respons, beban, kegagalan, dan keterbatasan sumber daya. Metrik organisasi lain tidak langsung menggantikan pengamatan kesehatan layanan.

**Rujukan konsep:** N07. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 059

**Jawaban C — Menilai keterkaitan dampak, durasi, deduplikasi, dan tindakan yang dapat dilakukan**

Alarm perlu memberi sinyal yang dapat ditindaklanjuti. Penyaringan berbasis dampak dan durasi mengurangi noise tanpa meniadakan pengamatan; setiap alarm penting memerlukan rute respons.

**Rujukan konsep:** N07, N08. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 060

**Jawaban E — Mengukur beban puncak, bottleneck, dan batas kapasitas lalu menguji skenario representatif**

Rata-rata menyembunyikan puncak. Uji beban representatif dan pemeriksaan dependensi membantu memilih perbaikan yang benar-benar mengurangi bottleneck.

**Rujukan konsep:** L14, L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 061

**Jawaban B — Kesepakatan pendukung belum selaras dengan komitmen layanan**

Janji layanan bergantung pada kemampuan tim dan pemasok. Selaraskan dukungan atau ubah rancangan yang disetujui; dokumen yang terpisah tetap berhubungan secara operasional.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 062

**Jawaban B — Menyampaikan dampak yang diketahui, tindakan, alternatif, dan jadwal pembaruan berikutnya**

Komunikasi perlu faktual dan berguna meskipun belum semua informasi diketahui. Nyatakan ketidakpastian dan waktu pembaruan; informasi teknis sensitif tidak diperlukan.

**Rujukan konsep:** L14, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 063

**Jawaban A — Menelusuri faktor sistem/proses serta menetapkan tindakan, pemilik, dan tenggat**

Label human error tidak menjelaskan mengapa kontrol memungkinkan kegagalan. Tindakan yang dimiliki dan dapat diuji lebih berguna untuk mencegah pengulangan.

**Rujukan konsep:** L14, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 064

**Jawaban B — Memverifikasi alur bisnis, konsistensi data, integrasi, dan target pemulihan**

Pemulihan teknis belum membuktikan proses layanan dapat dipakai. Uji dependensi dan rekonsiliasi mengungkap kegagalan yang tidak terlihat pada status service.

**Rujukan konsep:** L21. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 065

**Jawaban C — Interaksi perubahan dan kesulitan mengidentifikasi sumber gangguan**

Perubahan paralel dapat mempersulit atribusi dan pemulihan. Koordinasikan dependensi, urutan, serta pengujian dan rencana rollback masing-masing.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 066

**Jawaban B — Mencatat bukti dan dampak lalu mengeskalasi sesuai jalur sambil menjaga komunikasi**

Eskalasi memindahkan penanganan ke pihak berwenang tanpa melepaskan pencatatan dan komunikasi. Penutupan tanpa penyelesaian hanya memperbaiki statistik semu.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 067

**Jawaban E — Metrik penutupan tidak lagi mewakili penyelesaian dan perlu dikaitkan dengan hasil pengguna**

Ukuran mudah dimanipulasi bila tidak terhubung dengan hasil. Periksa pemulihan, pembukaan ulang, kepuasan, dan definisi closure; jangan menyamakan status administratif dengan masalah teratasi.

**Rujukan konsep:** L14. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 068

**Jawaban C — Menetapkan lingkungan, otorisasi, dan perlindungan data yang sesuai selama latihan**

Latihan tetap memproses data dan memiliki risiko akses atau pengiriman keluar. Gunakan data yang sesuai, pembatasan, dan pengujian integrasi yang aman tanpa merusak tujuan pemulihan.

**Rujukan konsep:** L21, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.
