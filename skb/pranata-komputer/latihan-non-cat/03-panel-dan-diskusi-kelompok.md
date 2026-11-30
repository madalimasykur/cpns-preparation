# Delapan latihan panel dan diskusi kelompok

[Indeks non CAT](README.md) | [Tes kasus](02-tes-kasus.md)

Ini simulasi belajar orisinal, bukan prosedur resmi seleksi. **Panel** berarti satu peserta menanggapi beberapa penguji dengan sudut pandang berbeda. **Diskusi kelompok** berarti beberapa peserta merumuskan hasil bersama. Gunakan aturan penyelenggara jika format sesungguhnya berbeda, termasuk jika tidak boleh menunjuk ketua.

## Tata cara latihan

Untuk diskusi kelompok, gunakan 4–6 peserta: baca kasus 5 menit, diskusi 20 menit, susun rekomendasi 5 menit, presentasi dan sanggahan 10 menit. Untuk panel: baca 5 menit, pemaparan 5 menit, pertanyaan 10 menit. Semua durasi adalah saran latihan.

Peran skenario bukan kewenangan peserta yang sesungguhnya. Bila tidak ada ketua, koordinasikan alur dan pencatatan dengan persetujuan kelompok. Jangan memaksakan diri memimpin atau mendominasi. Satu pengamat mencatat kontribusi berbukti, respons terhadap sanggahan, dan keterlibatan peserta lain.

Rubrik individu 0–4 per dimensi: **analisis masalah; alasan teknis/risiko; kolaborasi dan mendengar; komunikasi; akuntabilitas dan keputusan**. Nilai kelompok juga diberikan terpisah pada rekomendasi, sehingga peserta yang berbicara paling lama tidak otomatis mendapat nilai tertinggi. Tidak ada satu opsi teknologi yang harus selalu menang.

## D01 Anggaran digitalisasi terbatas

**Format:** diskusi kelompok. Ada anggaran 150 juta. Usulan X senilai 100 juta memperbaiki akses lintas unit yang bermasalah. Y senilai 80 juta memperindah dashboard. Z senilai 50 juta menyiapkan restore yang belum pernah diuji. Nilai manfaat tiap usulan belum tervalidasi. Layanan publik bergantung pada sistem tersebut.

**Peran:** pemilik layanan, tim aplikasi, keamanan, operasi, dan perencana anggaran. **Tugas:** sepakati prioritas, pertanyaan klarifikasi, lingkup yang dapat dilakukan, risiko sisa, serta indikator hasil. Jangan menganggap semua usulan dapat dipotong biayanya tanpa mengubah kelayakan.

**Pembahasan:** X+Z pas 150 juta dan tampak kuat dari sisi pengendalian, tetapi perlu memeriksa dampak, urgensi, cakupan, serta kewajiban sebelum menyimpulkan. Y dapat memiliki manfaat yang sah, namun bukti harus sebanding. Rekomendasi bersyarat lebih baik daripada angka manfaat rekaan.

**Keluaran:** tabel opsi dan keputusan beserta syarat. **Sanggahan:** “Bagaimana jika dashboard dibutuhkan untuk kewajiban pelaporan besok?” **Bukti yang dinilai:** kelompok memperbarui prioritas berdasarkan fakta baru, bukan mempertahankan pilihan karena gengsi. **Rujukan:** L13, L17, L21.

## D02 Publikasi data dan pelindungan informasi

**Format:** panel. Pimpinan meminta dashboard terbuka berisi detail permohonan agar transparan. Data mencakup identitas dan status pemeriksaan. Belum ada penetapan data mana yang boleh dibuka.

**Peran penguji:** pemilik layanan menuntut transparansi; pengelola data meminta kegunaan; keamanan menilai paparan. **Tugas peserta:** sampaikan rancangan publikasi yang mencapai tujuan secara proporsional dan keputusan apa yang masih memerlukan otorisasi.

**Pembahasan:** Bedakan informasi agregat dari data individu. Tinjau tujuan, dasar, klasifikasi, risiko identifikasi ulang, hak akses, dan retensi. Pertimbangkan penyajian agregat atau pembatasan detail sesuai kebutuhan dan ketentuan. Jangan menganggap seluruh informasi publik boleh dibuka tanpa pemeriksaan atau semua data harus dirahasiakan.

**Keluaran:** satu halaman desain publikasi, pemilik keputusan, dan kasus uji. **Sanggahan:** “Apakah menghapus nama sudah cukup?” **Jawaban yang kuat:** menilai pengenal tidak langsung dan kombinasi atribut, lalu menetapkan validasi. **Rujukan:** L16, L18, L22.

## D03 Migrasi cloud atau perbaikan lokal

**Format:** diskusi kelompok. Server lokal sering mengalami gangguan. Vendor menawarkan cloud dengan janji lebih andal, tetapi koneksi internet kantor belum memiliki redundansi. Data dan kontrak belum dikaji.

**Peran:** operasi lokal, arsitektur, pemilik layanan, pengadaan, keamanan. **Tugas:** bandingkan perbaikan lokal, cloud, dan transisi bertahap; sepakati bukti yang diperlukan sebelum memilih.

**Pembahasan:** Pertimbangkan akar gangguan, kebutuhan layanan, biaya, jaringan, data, pembagian tanggung jawab, backup, exit plan, dan kompetensi operasi. Cloud dapat membantu tetapi menambah dependensi dan tidak otomatis menghapus kebutuhan pengamanan maupun pemulihan. Perbaikan lokal juga perlu dukungan dan kapasitas yang layak.

**Keluaran:** matriks pilihan, risiko, pilot, dan kriteria go/no-go. **Sanggahan:** “Vendor menjamin availability, mengapa masih perlu uji?” **Bukti yang dinilai:** kemampuan membedakan janji satu komponen dari hasil layanan menyeluruh. **Rujukan:** L13, L17, L21.

## D04 Tekanan peluncuran dan temuan keamanan

**Format:** panel. Demo pimpinan besok, tetapi API dapat membuka dokumen unit lain. Tim mengusulkan menyembunyikan tombol sebagai perbaikan sementara.

**Peran penguji:** pimpinan proyek menuntut demo; penguji keamanan meminta perbaikan; pemilik proses memerlukan layanan. **Tugas peserta:** usulkan opsi konkret dengan batas keputusan serta bukti yang dibutuhkan.

**Pembahasan:** Tombol tersembunyi tidak menegakkan otorisasi. Opsi dapat berupa perbaikan server dan pengujian ulang, demo terisolasi dengan data aman, pembatasan fitur, atau penundaan ruang lingkup yang terdampak. Pilih sesuai paparan dan kewenangan, dokumentasikan risiko. Hasil uji yang gagal tidak boleh diubah menjadi lulus hanya karena risiko diterima.

**Keluaran:** opsi demo/rilis, risiko, otorisasi, dan uji positif/negatif. **Sanggahan:** “Jika atasan memerintahkan, apakah Anda akan menandatangani?” **Bukti yang dinilai:** integritas dengan solusi praktis dan eskalasi yang tepat. **Rujukan:** T4, L17, L20.

## D05 Menyamakan indikator lintas unit

**Format:** diskusi kelompok. Unit A menghitung permohonan selesai berdasarkan tanggal keputusan; B berdasarkan tanggal pengiriman hasil; pimpinan meminta satu angka bulanan. Kedua definisi melayani tujuan yang berbeda.

**Peran:** produsen A, produsen B, pengelola data, pemilik indikator, analis. **Tugas:** sepakati cara menampilkan indikator tanpa menghilangkan makna masing-masing dan rencanakan rekonsiliasi.

**Pembahasan:** Klarifikasi keputusan yang akan didukung. Bisa diperlukan dua indikator yang diberi nama jelas, atau satu indikator utama dengan definisi yang disahkan. Tetapkan periode, zona waktu, sumber, status, dan lineage. Jangan merata-ratakan total atau memaksa satu unit dianggap salah hanya karena definisinya berbeda.

**Keluaran:** definisi indikator, metadata, pemilik, dan contoh penghitungan. **Sanggahan:** “Mengapa tidak langsung disatukan lewat ETL?” **Bukti yang dinilai:** kemampuan menjelaskan bahwa alat integrasi tidak menggantikan kesepakatan makna. **Rujukan:** L16, T9.

## D06 Respons insiden dan informasi publik

**Format:** panel. Beredar dugaan kebocoran data. Log menunjukkan akses tidak biasa, tetapi cakupan belum dipastikan. Pengguna meminta jawaban segera.

**Peran penguji:** komunikasi publik, keamanan, pemilik layanan. **Tugas peserta:** jelaskan 30 menit pertama, informasi yang bisa disampaikan, siapa mengambil keputusan, dan bukti yang dijaga.

**Pembahasan:** Koordinasikan respons melalui penanggung jawab; batasi dampak secara berwenang; jaga bukti serta privasi; bedakan dugaan dan temuan. Komunikasi menyebut fakta yang telah diketahui dan jadwal pembaruan tanpa mengumumkan detail eksploit/identitas korban. Kewajiban pemberitahuan dinilai pihak yang berwenang berdasarkan ketentuan yang berlaku; jangan mengarang tenggat atau menyatakan “tidak bocor” sebelum bukti cukup.

**Keluaran:** rencana tindakan dan draf pembaruan singkat untuk latihan, tidak dikirim. **Sanggahan:** “Mengapa tidak menghapus log yang mengandung data pribadi?” **Bukti yang dinilai:** keseimbangan proteksi bukti, minimisasi, dan akses terbatas. **Rujukan:** L18, L22, N06.

## D07 Vendor gagal memenuhi serah terima

**Format:** diskusi kelompok. Aplikasi sudah dipakai, tetapi dokumentasi, hak akses institusional, dan pelatihan belum lengkap. Vendor meminta berita acara penerimaan penuh hari ini. Kontrak perlu diperiksa sebelum keputusan formal.

**Peran:** pemilik layanan, pengelola kontrak, operasi, pengembang vendor, keamanan. **Tugas:** tentukan informasi kontrak yang diperlukan, gap penerimaan, opsi tindak lanjut, dan kontinuitas layanan.

**Pembahasan:** Bedakan kondisi faktual, syarat kontrak, dan kewenangan penandatangan. Catat deliverable belum terpenuhi dan bukti uji; susun tindak lanjut dengan pemilik serta tenggat. Penerimaan bersyarat hanya ditawarkan jika dimungkinkan dan disetujui pihak berwenang. Jangan memberi kesan bahwa aplikasi dapat dibuka berarti semua kewajiban selesai.

**Keluaran:** daftar gap, rencana pemenuhan, dan keputusan yang perlu dieskalasi. **Sanggahan:** “Jika tidak ditandatangani, dukungan berhenti besok.” **Bukti yang dinilai:** kemampuan menjaga kontinuitas tanpa menyatakan kondisi palsu atau mengarang ketentuan kontrak. **Rujukan:** L13, L15, L20.

## D08 Layanan inklusif dengan tenggat pendek

**Format:** diskusi kelompok. Dalam dua minggu portal harus digunakan masyarakat. Anggaran cukup untuk sebagian perbaikan. Masalah: label form tidak dapat dibaca teknologi bantu, gambar prosedur 12 MB, dan notifikasi gagal tidak menjelaskan tindakan pengguna. Ada usulan menghabiskan waktu untuk animasi pembuka.

**Peran:** pengguna layanan, UI, backend, penguji aksesibilitas, pemilik proses. **Tugas:** sepakati tiga prioritas, kriteria penerimaan, pembagian kerja, dan risiko yang belum terselesaikan.

**Pembahasan:** Prioritaskan penyelesaian alur inti dan hambatan akses berdasarkan bukti. Rancangan yang kuat mencakup label/struktur, ukuran media yang sesuai, serta pesan kegagalan yang membantu tanpa mengekspos detail internal. Uji pada jaringan dan perangkat yang ditentukan serta gunakan keyboard/teknologi bantu. Animasi bisa bernilai tetapi tidak otomatis mendahului hambatan layanan.

**Keluaran:** backlog singkat dan bukti uji untuk tiap prioritas. **Sanggahan:** “Bagaimana jika animasi adalah permintaan pimpinan?” **Bukti yang dinilai:** menjelaskan dampak dan opsi ruang lingkup secara hormat, bukan sekadar menolak. **Rujukan:** T7, N18, L20.

## Kalimat fasilitasi yang dapat dilatih

- “Kita sudah sepakat tujuannya; asumsi apa yang masih perlu diuji sebelum memilih opsi?”
- “Saya melihat risiko ini. Bagaimana pandangan rekan dari sisi layanan atau data?”
- “Opsi A dan B memiliki kelebihan berbeda. Mari bandingkan dengan kriteria yang sama.”
- “Apakah ada pendapat yang belum tercatat? Kita masih memiliki waktu untuk menilai alternatif.”
- “Kesimpulan sementara kita adalah ini, dengan dua syarat dan satu risiko yang perlu eskalasi.”

Nilai fasilitasi berasal dari dampaknya pada kerja kelompok, bukan banyaknya kalimat yang diucapkan. Berbeda pendapat dapat menghasilkan keputusan yang lebih baik bila alasannya diperiksa dan peserta lain tetap didengar.
