# Sumber, lisensi, dan catatan kurasi

Sumber: [JalurASN](https://github.com/RokiFauziErenJaegar/jalurasn), commit `73b0d96e392402030b158bb1200ce1fc87c7c194`, diunduh 30 November 2026. Penulis/hak cipta: Roki Fauzi, 2026. [Lisensi MIT asli](sumber/LICENSE-JalurASN.txt) disertakan utuh. README sumber mengizinkan pemakaian/penyalinan untuk membantu pejuang CPNS; paket lokal ini untuk belajar.

## Proses

Lima berkas sumber awal (paket 01–05) masing-masing berisi 110 soal (total 550 entri), disimpan utuh di `sumber/`. Ada 534 teks pertanyaan unik setelah normalisasi huruf dan spasi. Duplikat tidak dipakai dua kali; kemiripan konsep masih mungkin. Setelah menyingkirkan soal bermasalah serta sebagian materi pelengkap lama, dipilih **500 pertanyaan unik**. JSON mentah merupakan arsip sumber dan tidak dihitung sebagai soal latihan tambahan.

Urutan pilihan diacak tetap untuk mengurangi kebiasaan menebak posisi. Kunci/bobot dipetakan ulang; rujukan huruf opsi pada pembahasan yang terdeteksi juga disesuaikan. ID asli dan URL berkas pada commit tertentu disertakan per soal. Label asli dipertahankan pada `source_subtopic` dan ditampilkan terpisah dari label editorial. Submateri editorial mengikuti isi yang diuji, termasuk pemisahan Pancasila, UUD, NKRI, Bhinneka Tunggal Ika, dan Bahasa Indonesia.

Bank daring ini terutama mengikuti pola materi lama; penalaran induktif serta penalaran matriks 2026 dilengkapi pada paket dasar dan bab materi, bukan diklaim sudah banyak tersedia dalam sumber ini. Dua analogi verbal dipertahankan sebagai latihan relasi pendukung, bukan daftar subkompetensi verbal 2026.

## Batas pemeriksaan

Rujukan primer untuk pendalaman koreksi: [UUD 1945 pada JDIH DPR](https://jdih.dpr.go.id/index/uu1945) untuk prosedur konstitusional serta [penjelasan jenis korupsi oleh KPK](https://aclc.kpk.go.id/aksi-informasi/Eksplorasi/20220524-ayo-kenali-dan-hindari-30-jenis-korupsi-ini) untuk membedakan bentuk-bentuk korupsi. Ketentuan ujian mengikuti [KepmenPANRB 674/2026](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf), bukan README bank soal sumber.

Struktur seluruh 500 soal, opsi, kunci, bobot, tautan lokal, dan keunikan teks diperiksa otomatis. Peninjauan isi mencakup logika, hitungan, dan sejumlah fakta/pertimbangan sikap; ini bukan validasi psikometrik atau pengesahan BKN atas setiap butir. Bobot TKP dari sumber merupakan penilaian latihan dan urutan opsi tengah dapat diperdebatkan. Penjelasan sumber tidak selalu membahas setiap pengecoh; gunakan pembahasan bersama bab konsep.

PDF penerbit lain disimpan terpisah dan **tidak** diekstrak massal ke bank Markdown ini. Jumlah soal dalam PDF tidak dijumlahkan ke 500 karena tumpang tindih dan kualitasnya belum diperiksa satu per satu.

## Penyempurnaan yang dicatat

- **P1-TIU-11:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P3-TIU-16:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P3-TIU-30:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P3-TWK-03:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P4-TWK-19:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P5-TWK-15:** Perjelas redaksi, pembuktian, atau batas kesimpulan; perubahan terlihat pada berkas pembahasan dan JSON terkurasi.
- **P1-TKP-02:** Koreksi bobot untuk menempatkan pelolosan berkas tidak valid paling rendah; opsi terbaik tetap.

## Entri tidak dipilih

| ID sumber | Alasan |
|---|---|
| P1-TWK-27 | Kunci sumber memakai frasa para hadirin; persoalan kehematan dan kemungkinan tiadanya opsi yang sepenuhnya tepat. |
| P1-TIU-03 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P1-TIU-04 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P1-TIU-05 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P1-TIU-10 | Tidak menghasilkan kesimpulan keberadaan yang pasti; pilihan kemungkinan kurang cocok sebagai latihan deduksi pasti. |
| P1-TIU-34 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P2-TIU-01 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P2-TIU-02 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P2-TIU-03 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P2-TIU-04 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P2-TIU-05 | Premis menyamakan lulus SKD dengan hak mengikuti SKB sehingga berpotensi mengajarkan aturan seleksi yang tidak lengkap. |
| P2-TIU-09 | Lebih dari satu opsi susunan memenuhi syarat di antara bila kedekatan tidak diwajibkan. |
| P2-TIU-32 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-33 |
| P2-TIU-34 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-34 |
| P2-TIU-35 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P3-TIU-32 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P3-TIU-35 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-33 |
| P4-TIU-01 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-02 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-03 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-04 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-05 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-06 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-07 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-08 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-09 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P4-TIU-12 | Keberadaan sebagian peserta apel tidak dijamin oleh premis universal; kesimpulan kemungkinan memerlukan kehati-hatian. |
| P4-TIU-16 | Menyangkal anteseden: bukan anggota tidak membuktikan tidak memiliki kewajiban dari sumber lain. |
| P4-TIU-19 | Konfigurasi tempat duduk dan makna kanan/kiri/berhadapan kurang ditentukan. |
| P4-TIU-34 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P4-TIU-35 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P5-TWK-07 | Klaim organisasi pertama memakai istilah Indonesia memerlukan batasan sejarah dan nomenklatur lebih cermat. |
| P5-TIU-01 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-33 |
| P5-TIU-02 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P2-TIU-33 |
| P5-TIU-03 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-33 |
| P5-TIU-05 | Urutan isian kotak tidak menetapkan transformasi yang cukup kuat untuk memastikan kelanjutan. |
| P5-TIU-06 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P4-TIU-35 |
| P5-TIU-07 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-34 |
| P5-TIU-08 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P4-TIU-35 |
| P5-TIU-09 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P4-TIU-35 |
| P5-TIU-10 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P5-TIU-11 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P5-TIU-12 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P5-TIU-13 | Pertanyaan sama setelah normalisasi spasi/huruf; pertama: P1-TIU-35 |
| P5-TIU-15 | Rangkaian merah-biru-kuning dapat menempati 2–4 atau 3–5; posisi ujung kanan tidak tunggal. |
| P5-TIU-20 | Rapat dapat pukul 13.00, sehingga sosialisasi bisa 08.00 atau 10.00; jawaban sumber tidak pasti. |
| P5-TIU-25 | Opsi B dan D sama-sama mengikuti premis; terdapat lebih dari satu jawaban benar. |
| P5-TIU-26 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P5-TIU-27 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |
| P5-TIU-28 | Materi pelengkap dari cakupan lama; tidak dipilih agar fokus 2026. Dua analogi dasar dipertahankan sebagai fondasi relasi. |

[Indeks bank](README.md)

## Audit penempatan dan perluasan

Audit berikutnya meninjau penempatan 500 entri dan memperbarui 69 entri pada label/redaksi/pembahasan. [Daftar ID yang diperbarui](../data/audit-penempatan.json) dan [kriteria penempatan](../SUMBER-DAN-CAKUPAN.md) tersedia. Pemeriksaan penempatan tidak berarti seluruh kunci dan bobot sudah divalidasi substantif tuntas.

- NET-TWK-004: rujukan pengecoh chauvinisme seharusnya E, bukan C, sesuai opsi lokal.
- NET-TWK-003: menghapus generalisasi bahwa tidak ada organisasi modern sebelum Budi Utomo.
- NET-TWK-044: memperbaiki arah penyerahan kedaulatan oleh Belanda kepada RIS.
- NET-TWK-053: mengganti label ancaman hibrida yang tidak dibuktikan contoh menjadi gabungan ancaman digital.
- NET-TWK-086: akhiran saja tidak menyatukan gabungan kata; bentuknya kerja samanya.
- NET-TWK-146: membetulkan bentuk saksama pada pembahasan.
- Halaman TWK/TIU: pengantar bobot TKP diganti sesuai penilaian satu kunci.

[Tryout lengkap 10 paket](../tryout-jalurasn/README.md) menampilkan seluruh 1.100 entri asli, termasuk yang tidak dipilih di bank 500. JSON paket 06–10 kini ikut diarsipkan; manifest 500 tetap mencatat lima paket yang menjadi asal seleksi. Manifest arsip 10 paket berada pada folder tryout. Lisensi dan SHA-256 disertakan.
