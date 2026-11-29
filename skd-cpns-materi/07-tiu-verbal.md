# 07 — TIU verbal: silogisme, induktif, dan analitis

## 1. Silogisme dan deduksi

Deduksi mencari kesimpulan yang **pasti benar jika premis benar**. Tugas Anda bukan menilai apakah premis realistis, melainkan memeriksa hubungan logisnya. Jangan memasukkan pengalaman pribadi sebagai premis tambahan.

### Kuantor

| Pernyataan | Makna | Yang tidak otomatis mengikuti |
|---|---|---|
| Semua A adalah B | Anggota A termasuk B | Semua B adalah A |
| Tidak ada A yang B | A dan B tidak beririsan | Semua yang bukan A adalah B |
| Sebagian A adalah B | Ada paling sedikit satu anggota yang termasuk keduanya | Sebagian A pasti bukan B |
| Sebagian A bukan B | Ada anggota A di luar B | Semua A bukan B |

Kata “sebagian” secara logis tidak selalu berarti “sebagian tetapi tidak semuanya”. Dalam deduksi formal, “semua A adalah B” juga tidak dengan sendirinya menjamin A memiliki anggota. Untuk menyimpulkan keberadaan, cari premis seperti “ada” atau “sebagian”.

**Contoh:** semua auditor dalam tim mengikuti pelatihan. Sebagian pegawai adalah auditor dalam tim. Kesimpulan: sebagian pegawai mengikuti pelatihan. Keberadaan anggota diperoleh dari premis kedua. Kesimpulan “semua pegawai mengikuti pelatihan” tidak didukung.

### Implikasi

Jika P maka Q ditulis P → Q. Bentuk yang sah:

- P → Q; P benar; maka Q benar (**modus ponens**).
- P → Q; Q salah; maka P salah (**modus tollens**).
- P → Q dan Q → R; maka P → R (rantai implikasi).

Yang tidak sah: Q benar lalu menyimpulkan P benar; atau P salah lalu menyimpulkan Q salah. “Jika hujan, halaman basah” tidak berarti halaman basah hanya karena hujan; mungkin ada penyiram.

**Syarat perlu dan cukup:** “Lulus verifikasi hanya jika berkas lengkap” berarti lulus → lengkap. Kelengkapan adalah syarat perlu; belum tentu cukup untuk lulus. “Jika berkas lengkap maka diproses” berarti lengkap cukup untuk memicu pemrosesan sesuai premis soal.

### Negasi

Negasi “semua A adalah B” ialah “ada A yang bukan B”, bukan “semua A bukan B”. Negasi P dan Q ialah bukan P atau bukan Q. Negasi P atau Q ialah bukan P dan bukan Q. “Atau” dalam logika biasanya inklusif, kecuali soal menegaskan tepat satu.

## 2. Penalaran induktif

Induksi mencari pola dan kesimpulan yang **paling berpeluang benar**, bukan kepastian mutlak. Perbedaannya dengan silogisme perlu dikuasai agar tidak menolak seluruh generalisasi hanya karena belum pasti.

**Contoh:** selama empat pekan, loket tambahan selalu diikuti penurunan waktu tunggu pada jam sibuk. Hipotesis yang layak: penambahan kapasitas loket mungkin membantu mengurangi antrean dalam kondisi serupa. Klaim “loket tambahan pasti satu-satunya penyebab” melampaui bukti.

Periksa lima hal:

1. **Jumlah pengamatan:** dua pengalaman belum tentu mewakili populasi.
2. **Keterwakilan:** sampel pengguna mahir aplikasi tidak mewakili semua warga.
3. **Konsistensi pola:** adakah pengamatan yang bertentangan?
4. **Penjelasan alternatif:** apakah jumlah pemohon juga turun?
5. **Cakupan kesimpulan:** semakin luas klaim, semakin kuat bukti yang dibutuhkan.

Untuk soal memperkuat argumen, pilih informasi yang membuat hubungan alasan-kesimpulan lebih masuk akal, misalnya pola tetap terlihat ketika volume pemohon setara. Untuk memperlemah, cari faktor pengganggu atau contoh tandingan relevan. Informasi yang benar tetapi tidak terkait tidak membantu.

### Analogi sebagai latihan pendukung

Analogi kata melatih ketepatan relasi: dokter : pasien sepadan dengan guru : murid pada relasi profesi dan penerima layanan. Jangan memilih pasangan hanya karena sama-sama berada di sekolah atau rumah sakit. Analogi verbal adalah pelengkap fondasi relasi; pada daftar 2026, subkompetensi verbal yang dinyatakan ialah silogisme, induktif, dan analitis.

## 3. Penalaran analitis

Soal analitis memuat sekumpulan syarat tentang posisi, jadwal, keanggotaan, atau keputusan. Ubah kalimat menjadi model singkat agar memori kerja tidak terbebani.

**Contoh urutan:** A, B, C, D menempati posisi 1–4. A sebelum B, C tepat setelah B, D di posisi pertama. D mengisi posisi 1. Pasangan B–C hanya dapat berada di 3–4 karena A perlu di depan B dan posisi pertama sudah terisi. Urutannya D–A–B–C.

**Contoh pemilihan:** tepat dua dari A, B, C dipilih. Jika A dipilih maka B tidak dipilih. Kombinasi yang valid: A–C dan B–C. A–B tidak valid, dan memilih hanya C melanggar jumlah anggota. Periksa seluruh syarat, bukan hanya implikasi.

### Teknik praktis

- Buat kotak posisi atau tabel orang × tugas.
- Bedakan “sebelum” dari “tepat sebelum”; keduanya berbeda.
- Kerjakan syarat yang paling membatasi terlebih dahulu.
- Pertanyaan “pasti” memerlukan hal yang benar pada **semua** susunan valid.
- Pertanyaan “mungkin” cukup satu susunan valid.
- Untuk membantah “pasti”, cukup temukan satu contoh tandingan yang memenuhi seluruh syarat.

Jangan mengubah “A hanya jika B” menjadi “A jika B”. Tulis panah dan uji dengan contoh kecil bila ragu.

## Pola kesalahan

Membalik implikasi, menganggap semua objek pasti ada, lupa syarat jumlah, menambahkan asumsi kedekatan, dan memilih generalisasi terlalu mutlak. Catat jenis kesalahan ini saat menilai [latihan TIU](../skd-cpns-soal-pembahasan/03-soal-tiu.md).

[Daftar isi](README.md)
