# Manajemen Risiko TI Kunci dan pembahasan

[Indeks bank](README.md) | [Kembali ke soal](04-risiko-soal.md)

Rujukan L menunjuk panduan lokal; N menunjuk referensi primer tambahan yang dipetakan pada katalog sumber. Rujukan lama T tetap menunjuk daftar dasar. Pembahasan dan pemilihan opsi ditulis penyusun.

### Pembahasan 103

**Jawaban C — Least privilege.**

Hak akses melampaui kebutuhan tugas. Peran baca agregat tidak memerlukan hak hapus produksi. Kontrol performa atau normalisasi bukan pengganti pembatasan kewenangan. **Rujukan:** T4; pelajari least privilege.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 25.

### Pembahasan 104

**Jawaban B — Pemeriksaan otorisasi atas objek pada server untuk setiap permintaan.**

Login membuktikan identitas, bukan hak atas seluruh objek. Server harus memeriksa pengguna, objek, dan tindakan yang diizinkan. ID sulit ditebak atau tombol tersembunyi tidak menggantikan pemeriksaan itu. **Rujukan:** T4.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 26.

### Pembahasan 105

**Jawaban D — Ancaman = upaya penyalahgunaan akun; kerentanan = kata sandi lemah tanpa kontrol tambahan.**

Upaya penyalahgunaan adalah ancaman; kelemahan kredensial/kontrol adalah kerentanan yang bisa dimanfaatkan. Dampak dan pemilik aset merupakan unsur berbeda dalam analisis. **Pelajari:** threat, vulnerability, impact.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 27.

### Pembahasan 106

**Jawaban A — Risiko residual.**

Residual adalah risiko setelah memperhitungkan kontrol yang dianalisis. Backup tidak membuat risiko otomatis nol, misalnya jika restore gagal. Risiko inheren pada soal adalah penilaian sebelum kontrol tersebut. **Pelajari:** inheren versus residual.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 28.

### Pembahasan 107

**Jawaban E — X karena 12 lebih besar dari 10.**

X=`4 × 3 = 12`; Y=`2 × 5 = 10`. Berdasarkan metode soal, X lebih tinggi. Dalam praktik, batas toleransi dan aturan eskalasi dapat menambah pertimbangan; matriks ini bukan standar universal. **Pelajari:** asumsi metode penilaian risiko.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 29.

### Pembahasan 108

**Jawaban C — Membatasi akses terdampak, menjaga bukti, dan mengeskalasi ke tim berwenang.**

Batasi dampak melalui tindakan yang berwenang, pertahankan bukti, dan eskalasi. Menghapus log atau membagikan token justru memperburuk situasi. Login sukses tidak membuktikan pemakai sah. **Pelajari:** respons insiden dan akuntabilitas.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 30.

### Pembahasan 109

**Jawaban B — Pemilik risiko atau pejabat berwenang menurut tata kelola instansi.**

Penerimaan risiko mengikuti pemilik risiko dan kewenangan yang ditetapkan. Teknisi memberi analisis/rekomendasi; kemampuan teknis tidak otomatis memberi mandat menerima konsekuensi lintas unit. **Pelajari:** risk ownership.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 31.

### Pembahasan 110

**Jawaban D — Catatan review periode terkait, keputusan peninjau, dan bukti pencabutan akses yang tidak sesuai.**

Catatan pelaksanaan, keputusan, dan tindak lanjut menunjukkan kontrol dijalankan pada periode yang dinilai. Kebijakan dan sosialisasi membuktikan rancangan/komunikasi, bukan seluruh pelaksanaan. **Pelajari:** desain kontrol versus efektivitas operasional.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal diagnostik lama nomor 32.

### Pembahasan 111

**Jawaban C — Confidentiality**

Kerahasiaan membatasi pembacaan atau pengungkapan oleh pihak tidak berwenang. Keutuhan berkaitan perubahan dan availability keterpakaian; satu insiden dapat memengaruhi lebih dari satu aspek bila bukti berkembang.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 112

**Jawaban D — Integrity**

Perubahan tidak sah merusak keutuhan dan keandalan data. Layanan tetap menyala tidak berarti data terpercaya; verifikasi perlu membandingkan perubahan dan otorisasinya.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 113

**Jawaban E — Availability**

Ketersediaan membahas akses dan penggunaan oleh pihak berwenang saat dibutuhkan. Pemeriksaan lanjutan tetap diperlukan untuk mengetahui apakah kerahasiaan atau integritas juga terganggu.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 114

**Jawaban C — Kegagalan media backup yang tidak diuji dapat membuat pemulihan layanan melewati RTO**

Pernyataan yang jelas menghubungkan kejadian, penyebab, dan dampak pada sasaran layanan. Kalimat umum tidak cukup membantu penetapan kontrol atau pemilik tindakan.

**Rujukan konsep:** L17, T12. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 115

**Jawaban A — Avoidance atau menghindari aktivitas sumber risiko**

Menghindari berarti memilih tidak menjalankan aktivitas yang menimbulkan risiko tersebut. Ini berbeda dari mengurangi kemungkinan sambil tetap menjalankan aktivitas atau membagi konsekuensi melalui kontrak.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 116

**Jawaban D — Sebagian konsekuensi dapat dialihkan sesuai polis, tetapi risiko operasional dan kewajiban lain tetap perlu dikelola**

Pembagian konsekuensi mengikuti syarat kontrak dan tidak menghapus semua dampak. Pencegahan, respons, serta kewajiban institusional tetap memerlukan pengelolaan.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 117

**Jawaban A — Pemeriksaan izin server sebelum mengembalikan objek**

Pemeriksaan sebelum operasi merupakan pencegahan. Audit/log dapat mendeteksi dan restore memulihkan; ketiganya saling melengkapi tanpa harus identik.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 118

**Jawaban C — Alarm atas pola kegagalan login yang memenuhi ambang teruji**

Alarm mendeteksi indikasi untuk ditindaklanjuti, bukan otomatis membuktikan serangan. Pengaturan ambang dan konteks diperlukan agar respons tidak didominasi false positive.

**Rujukan konsep:** L22, N06. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 119

**Jawaban E — Pemisahan kewenangan yang bertentangan dan review independen yang sesuai**

Kombinasi kewenangan memungkinkan penyalahgunaan tanpa pengawasan. Pemisahan dan proteksi bukti mengurangi konflik, sedangkan perubahan tampilan tidak membatasi tindakan.

**Rujukan konsep:** L15, L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 120

**Jawaban A — Akses terbatas waktu dan lingkup, tercatat, diawasi, lalu dicabut**

Akses perlu sesuai tujuan dan durasi. Identitas individual serta pencabutan terverifikasi membantu akuntabilitas; kebutuhan mendesak tidak otomatis membenarkan akses permanen.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 121

**Jawaban B — Meninjau perubahan tugas dan mencabut hak yang tidak lagi diperlukan**

Hak akses mengikuti tugas yang berlaku, bukan akumulasi seluruh jabatan lama. Proses perubahan peran harus mencakup peninjauan dan bukti pencabutan.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 122

**Jawaban C — Dua langkah berbasis pengetahuan belum tentu dua faktor berbeda**

Faktor dibedakan menurut jenis bukti, bukan jumlah layar. Dua rahasia sama-sama sesuatu yang diketahui; autentikasi kuat pun tidak menggantikan pemeriksaan hak terhadap objek.

**Rujukan konsep:** L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 123

**Jawaban E — Hash password adaptif ber-salt menggunakan skema yang sesuai**

Verifikasi password tidak memerlukan penyimpanan plaintext yang dapat dibalik. Skema password hashing menambah biaya penebakan; salt membantu membedakan hash antarpassword sama. Base64 bukan proteksi kriptografis.

**Rujukan konsep:** N05. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 124

**Jawaban A — Pihak yang mengambil backup dan kunci dapat kehilangan hambatan perlindungan yang diharapkan**

Perlindungan enkripsi bergantung pada pengelolaan kunci dan akses. Menaruh keduanya dalam satu lingkup yang mudah diambil dapat melemahkan tujuan kerahasiaan tanpa merusak algoritmanya.

**Rujukan konsep:** L18, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 125

**Jawaban C — Enkripsi dengan kunci dapat dibalik untuk pemulihan plaintext; hash dirancang satu arah**

Fungsi hash sendiri tidak membuktikan siapa pengirimnya. Pilih mekanisme menurut kebutuhan kerahasiaan, pemeriksaan keutuhan, atau autentisitas; istilah kriptografi tidak dapat dipertukarkan.

**Rujukan konsep:** L18, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 126

**Jawaban C — Menghapus atau meredaksi rahasia dari log sambil menjaga informasi diagnosis yang perlu**

Log dapat menjadi sumber kebocoran kredensial. Redaksi dan pembatasan akses mempertahankan kegunaan diagnosis tanpa menyimpan rahasia yang tidak dibutuhkan.

**Rujukan konsep:** N06. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 127

**Jawaban A — Identitas pelaku, waktu, objek, tindakan, dan hasil dengan proteksi yang sesuai**

Konteks dasar menghubungkan kejadian dengan tindakan yang dipertanggungjawabkan. Kelengkapan tetap proporsional terhadap tujuan serta pelindungan data; lebih banyak data sensitif tidak otomatis lebih baik.

**Rujukan konsep:** N06. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 128

**Jawaban D — Menjaga salinan asli, mencatat akses/transfer, dan memeriksa integritas salinan**

Integritas dan jejak penanganan membantu membedakan bukti asli dari hasil olahan. Analisis dapat memakai salinan, tetapi perubahan tidak boleh menghilangkan asal dan konteks.

**Rujukan konsep:** L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 129

**Jawaban D — Eksploitabilitas, paparan, dampak layanan, kontrol, serta kewajiban selain skor alat**

Skor teknis merupakan masukan penting, bukan keseluruhan risiko. Isolasi dapat mengurangi paparan tetapi harus dibuktikan dan tidak otomatis menghapus kewajiban perbaikan.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 130

**Jawaban A — False positive**

False positive adalah deteksi positif terhadap keadaan yang ternyata tidak sesuai ancaman yang dicari. False negative berarti ancaman ada tetapi tidak terdeteksi.

**Rujukan konsep:** L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 131

**Jawaban C — Memperoleh otorisasi dan menetapkan lingkup, waktu, batas, serta penanganan temuan**

Pengujian perlu mandat dan aturan untuk mencegah gangguan serta salah lingkup. Tujuan meningkatkan keamanan tidak otomatis memberi izin menguji semua aset.

**Rujukan konsep:** L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 132

**Jawaban D — Satu kompromi dapat menjangkau data utama dan salinan pemulihan**

Salinan yang dapat dimodifikasi oleh akun terkompromi berbagi risiko. Pembatasan, pemisahan, atau immutability dapat membantu sesuai desain, tetapi harus dibuktikan melalui uji.

**Rujukan konsep:** L21, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 133

**Jawaban C — Menilai risiko, menerapkan kontrol kompensasi, menetapkan pemilik dan batas waktu perbaikan**

Kontrol kompensasi mengurangi paparan sementara, bukan mengubah versi menjadi aman secara otomatis. Ada kebutuhan review dan penyelesaian karena efektivitas kontrol dapat berubah.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 134

**Jawaban E — Memeriksa kebutuhan dan dasar pemrosesan lalu membatasi data sesuai tujuan**

Pengumpulan perlu berhubungan dengan tujuan dan dasar yang berlaku. Potensi kebutuhan hipotetis bukan alasan otomatis memperluas data pribadi; verifikasi bisa dirancang lebih proporsional.

**Rujukan konsep:** L18, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 135

**Jawaban E — Mengarahkan keputusan prioritas dan eskalasi risiko**

Batas toleransi membantu menilai apakah risiko memerlukan perlakuan atau persetujuan lebih lanjut. Ia bukan mekanisme yang menghilangkan kejadian atau menggantikan kewenangan.

**Rujukan konsep:** L17. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.

### Pembahasan 136

**Jawaban D — Menilai ulang konteks, ancaman, paparan, kontrol, dan pemilik keputusan**

Perubahan paparan mengubah konteks dan kemungkinan kejadian. Review perlu mempertimbangkan jalur akses baru serta bukti kontrol; satu kontrol transport tidak melindungi seluruh lapisan.

**Rujukan konsep:** L17, L22. Lihat [katalog konsep](../sumber-internet/referensi-konsep.md) dan [sumber dasar](../01-dasar-resmi-dan-sumber.md).

**Asal:** Orisinal tambahan.
