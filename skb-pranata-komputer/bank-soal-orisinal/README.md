# Bank 204 soal orisinal SKB Pranata Komputer Ahli Pertama

[Indeks utama](../README.md) | [Sumber internet terpisah](../sumber-internet/README.md) | [Latihan non CAT](../latihan-non-cat/README.md)

Bank ini berisi **204 soal unik**: 48 soal diagnostik sebelumnya yang dimasukkan kembali, ditambah **156 soal baru**. Paket diagnostik lama adalah subset, bukan tambahan 48 soal lagi. Enam studi kasus lama juga tidak dihitung sebagai soal pilihan ganda.

Semua soal ditulis untuk belajar. Rujukan menunjukkan konsep yang dipelajari, bukan asal salinan soal. Enam bidang mengikuti acuan 2024; pembagian 34 soal per bidang adalah keputusan latihan, bukan bobot ujian. Kesulitan merupakan estimasi penyusun, belum hasil kalibrasi peserta.

Nomor baru 001–204 dipakai di seluruh bank. Nomor diagnostik lama ditunjukkan pada pembahasan dan peta cakupan untuk menghindari kebingungan.

| Bidang | Nomor | Soal | Pembahasan |
|---|---|---|---|
| IT Enterprise | 001–034 | [34 soal](01-enterprise-soal.md) | [34 pembahasan](01-enterprise-pembahasan.md) |
| Manajemen Layanan TI | 035–068 | [34 soal](02-layanan-soal.md) | [34 pembahasan](02-layanan-pembahasan.md) |
| Pengelolaan Data | 069–102 | [34 soal](03-data-soal.md) | [34 pembahasan](03-data-pembahasan.md) |
| Manajemen Risiko TI | 103–136 | [34 soal](04-risiko-soal.md) | [34 pembahasan](04-risiko-pembahasan.md) |
| Infrastruktur TI | 137–170 | [34 soal](05-infrastruktur-soal.md) | [34 pembahasan](05-infrastruktur-pembahasan.md) |
| Sistem Informasi dan Multimedia | 171–204 | [34 soal](06-sistem-multimedia-soal.md) | [34 pembahasan](06-sistem-multimedia-pembahasan.md) |

## Cara belajar

Kerjakan satu bidang dahulu, lalu campurkan bidang pada sesi berikutnya. Gunakan skor benar/34 untuk diagnosis bidang. Untuk seluruh bank, akurasi = benar/204 × 100%. Tidak ada passing grade resmi yang ditetapkan oleh paket ini.

[Peta cakupan 204 soal](cakupan.md) memuat topik, kesulitan, dan asal. Soal serta kunci berada pada berkas berbeda agar latihan tidak langsung membocorkan jawaban.

Data JSON menyimpan naskah, opsi, kunci, pembahasan, dan referensi. Untuk merender ulang setelah peninjauan data, jalankan `python bank-soal-orisinal/build_bank.py` dari folder paket. Skrip memeriksa kelengkapan struktur dan duplikasi persis; skrip tidak membuktikan seluruh konsep benar secara otomatis.
