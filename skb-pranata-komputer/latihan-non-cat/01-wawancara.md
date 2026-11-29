# Delapan latihan wawancara

[Indeks non CAT](README.md) | [Tes kasus](02-tes-kasus.md)

Durasi latihan: 2–3 menit jawaban utama dan 2 menit pendalaman per pertanyaan. Gunakan struktur **konteks, tanggung jawab, tindakan, hasil/bukti, pelajaran** untuk pengalaman nyata. Untuk hipotetis, bedakan fakta, asumsi, opsi, keputusan berwenang, dan verifikasi.

Lima dimensi penilaian masing-masing 0–4: **relevansi; ketepatan konsep; alasan dan bukti; akuntabilitas/integritas; komunikasi**. Jangkar ada di indeks. Arah jawaban berikut bukan satu naskah wajib atau pengalaman yang boleh diklaim sebagai milik peserta.

## W01 Motivasi dan pemahaman jabatan

**Pertanyaan:** Mengapa Anda memilih Pranata Komputer Ahli Pertama dan bagaimana pengalaman software engineering bisa membantu layanan instansi?

**Arah pembahasan:** Hubungkan motivasi ke hasil layanan publik dan lingkup jabatan, bukan hanya stabilitas pekerjaan. Pilih pengalaman yang benar seperti integrasi, pengujian, atau operasi; jelaskan kontribusi pribadi dan batas kewenangan. Tunjukkan kesiapan belajar tata kelola pemerintah, data, jaringan, dan multimedia. Jangan menyatakan Pranata Komputer semata-mata programmer atau otomatis menjadi pembuat seluruh kebijakan TI.

**Pendalaman:** Apa perbedaan kebutuhan perbankan dan instansi tujuan? Kesenjangan kompetensi apa yang Anda akui? Apa hasil yang realistis pada 90 hari pertama?

**Contoh kerangka:** “Pengalaman saya yang relevan adalah [fakta]. Kontribusi saya [tindakan], dibuktikan [hasil]. Pada instansi ini saya perlu mempelajari [mandat/proses] sebelum memilih solusi.”

**Bukti yang dicari:** pemahaman lingkup, hubungan pengalaman dengan layanan, dan rencana adaptasi realistis. **Rujukan:** R2; panduan lokal L13, L23.

## W02 Gangguan saat tenggat layanan

**Pertanyaan:** Layanan berhenti ketika masyarakat menghadapi tenggat. Pimpinan meminta segera menyala, tetapi penyebab belum jelas. Apa yang Anda lakukan?

**Arah pembahasan:** Tentukan dampak dan jalur koordinasi; kumpulkan bukti minimum; pakai pemulihan yang diuji dan berwenang; sediakan alternatif jika disetujui; komunikasikan fakta dan jadwal pembaruan. Pulihkan layanan sambil menjaga data dan bukti. Verifikasi alur bisnis setelah recovery lalu telusuri sebab serta tindakan pencegahan.

**Pendalaman:** Kapan rollback dipilih? Bagaimana jika restore lebih cepat tetapi kehilangan data melampaui RPO? Siapa yang berwenang menerima risiko itu?

**Hindari:** janji waktu tanpa bukti, restart semua komponen secara acak, atau menyembunyikan kehilangan data. **Bukti yang dicari:** prioritas, kontrol, pengukuran, dan komunikasi. **Rujukan:** L14, L21, L22.

## W03 Perbedaan pendapat teknis

**Pertanyaan:** Anda memilih pengembangan sistem yang ada, sedangkan rekan mengusulkan penggantian total. Bagaimana mencapai keputusan?

**Arah pembahasan:** Sepakati masalah dan kriteria hasil, lalu bandingkan opsi menggunakan fit-gap, biaya, risiko, kemampuan tim, migrasi, dukungan, dan tenggat. Uji asumsi melalui pilot yang terukur. Catat keputusan serta pihak berwenang; bantu pelaksanaan setelah keputusan ditetapkan sambil menyampaikan risiko yang masih terbuka.

**Pendalaman:** Jika pilihan Anda ditolak, bagaimana sikap Anda? Bukti apa yang akan membuat Anda berubah pendapat? Bagaimana mencegah diskusi menjadi persaingan vendor?

**Hindari:** menganggap senioritas atau teknologi terbaru otomatis menentukan pilihan. **Bukti yang dicari:** kesediaan mendengar, evaluasi sebanding, dan keputusan yang dapat ditelusuri. **Rujukan:** L13, L20.

## W04 Integritas dalam pelaporan

**Pertanyaan:** Anda diminta menandatangani hasil uji lulus padahal satu kontrol akses belum lolos, agar target proyek tercatat tercapai. Bagaimana respons Anda?

**Arah pembahasan:** Jelaskan temuan secara faktual dan tolak menyatakan hasil yang tidak sesuai bukti. Sajikan dampak, opsi perbaikan, pembatasan lingkup, atau penundaan yang proporsional kepada penanggung jawab. Ikuti jalur eskalasi dan dokumentasikan keputusan. Persetujuan menerima risiko tidak boleh diubah menjadi hasil uji lulus palsu.

**Pendalaman:** Apa beda menerima risiko dan memalsukan hasil? Bagaimana menjaga hubungan kerja? Bagaimana jika tekanan datang dari atasan langsung?

**Bukti yang dicari:** integritas, solusi konkret, dan penggunaan jalur resmi tanpa membuka informasi sensitif. **Rujukan:** L15, L17, L20.

## W05 Ketidaksesuaian angka laporan

**Pertanyaan:** Dashboard pimpinan dan laporan unit menampilkan total berbeda. Apa penjelasan dan langkah Anda sebelum menyatakan salah satunya keliru?

**Arah pembahasan:** Cocokkan definisi indikator, populasi, periode, zona waktu, status, sumber, dan waktu pembaruan. Periksa grain, join satu-ke-banyak, duplikasi, dan transformasi. Rekonsiliasikan sampel serta total pada cakupan yang sama. Sampaikan apa yang sudah terbukti dan perbaiki sumber/definisi bersama pemilik data.

**Pendalaman:** Apakah jumlah baris yang sama membuktikan nilai benar? Bagaimana jika definisi tiap unit sah tetapi berbeda? Siapa yang mengesahkan definisi bersama?

**Hindari:** memilih angka terbesar atau langsung menuduh operator. **Bukti yang dicari:** investigasi berurutan dan disiplin semantik. **Rujukan:** L16; N01–N03 sesuai masalah.

## W06 Kerahasiaan pengalaman kerja

**Pertanyaan:** Panel meminta contoh insiden nyata dari pekerjaan sebelumnya. Bagaimana menjelaskan kemampuan Anda tanpa membocorkan data organisasi?

**Arah pembahasan:** Gunakan contoh yang boleh diceritakan, anonimkan identitas dan detail sensitif, fokus pada peran pribadi, langkah, hasil yang dapat diungkap, serta pelajaran. Jangan menyebut kredensial, kerentanan yang belum ditangani, data pelanggan, atau rincian yang memudahkan identifikasi insiden. Jelaskan batas pengungkapan dengan tenang dan berikan ilustrasi generik bila diperlukan.

**Pendalaman:** Bagaimana membuktikan kontribusi tanpa membawa log rahasia? Jika tidak boleh menyampaikan metrik, alternatif bukti apa yang aman?

**Bukti yang dicari:** kejujuran dan kemampuan menjelaskan metode tanpa mengekspos informasi. **Rujukan:** L18, L22.

## W07 Kegagalan dan pembelajaran

**Pertanyaan:** Ceritakan pekerjaan yang hasilnya tidak sesuai rencana dan apa yang berubah setelahnya.

**Arah pembahasan:** Gunakan kejadian nyata dan bedakan keputusan sendiri dari keputusan tim. Jelaskan gejala, asumsi yang salah, tindakan pemulihan, dan perubahan proses atau pengujian. Sebutkan bukti tindak lanjut bila tersedia. Bila belum memiliki contoh yang sesuai, akui dan gunakan pengalaman lebih sederhana, bukan mengarang insiden besar.

**Pendalaman:** Apa yang seharusnya Anda lakukan lebih awal? Bagaimana memastikan tindakan perbaikan berjalan? Apa batas hasil yang belum terukur?

**Hindari:** menyalahkan semua pihak lain atau menyebut “sudah diperbaiki” tanpa perubahan konkret. **Bukti yang dicari:** refleksi, kepemilikan kontribusi, dan tindak lanjut. **Rujukan:** L14, L20, L23.

## W08 Menjelaskan pilihan kepada pimpinan nonteknis

**Pertanyaan:** Jelaskan dalam dua menit mengapa backup yang sukses belum cukup membuktikan kesiapan pemulihan, lalu usulkan satu keputusan.

**Arah pembahasan:** Hubungkan backup dengan kemampuan memulihkan layanan dan data, bukan hanya status file. Jelaskan perlunya uji restore, akses kunci, dependensi, integritas, dan pengukuran RTO/RPO. Usulkan latihan terisolasi dengan pemilik, waktu, biaya, serta bukti hasil. Gunakan bahasa dampak layanan; singkatan dijelaskan bila dipakai.

**Pendalaman:** Apa hasil minimum uji? Bagaimana melatih tanpa mengirim transaksi nyata ke pihak luar? Apa keputusan jika hasil tidak memenuhi target?

**Bukti yang dicari:** komunikasi ringkas, usulan reviewable, dan pengukuran. **Rujukan:** L21; N04 untuk batas dump database.
