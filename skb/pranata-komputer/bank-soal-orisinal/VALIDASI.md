# Catatan validasi materi

Tanggal pemeriksaan **30 November 2026**. Pemeriksaan berikut dijalankan setelah rendering akhir bank.

- Enam berkas data JSON masing-masing memuat 34 soal, total 204.
- Sebanyak 48 soal berasal dari paket diagnostik awal; 156 merupakan tambahan. Tidak ditemukan duplikasi persis setelah normalisasi naskah pertanyaan. Pemeriksaan ini bukan jaminan tidak ada konsep yang sengaja dilatih melalui beberapa skenario.
- Seluruh 204 naskah memiliki lima opsi A–E, satu kunci, pembahasan, topik, tingkat, asal, dan kode rujukan konsep yang terdaftar.
- Nomor serta kunci pada 12 berkas hasil render cocok dengan data. Tidak ada kunci tanpa soal atau soal tanpa pembahasan.
- ID W01–W08, K01–K08, dan D01–D08 lengkap; rubrik dan arah pembahasan diperiksa pada dokumennya.
- Pemeriksaan 550 tautan lokal tidak menemukan tujuan berkas yang hilang. Ini tidak menjamin tautan internet selalu tersedia.
- Pasangan pagar blok kode diperiksa; tidak ada token sitasi internal alat pencarian pada dokumen.
- Hitungan availability, success rate, error budget, burn rate, bandwidth, prefix, broadcast, pembagian subnet, VLSM, biaya tiga tahun, dan selisih RTO diperiksa ulang menggunakan Python standard library.
- Tiga hasil SQL diperiksa pada SQLite: agregasi unit/permohonan, agregasi pembayaran lunas tanpa penggandaan, dan COUNT/AVG dengan NULL.
- Naskah, pilihan, serta pembahasan ditinjau untuk batas asumsi dan kesesuaian konsep. Bagian khusus PostgreSQL dibandingkan dengan referensi primer, tanpa mengklaim uji runtime PostgreSQL.

Perintah render yang dijalankan dari folder workspace adalah `python skb/pranata-komputer/bank-soal-orisinal/build_bank.py`. Pemeriksaan tambahan dijalankan melalui skrip Python sementara di `/tmp/validate_skb_materials.py` pada sesi pengerjaan; skrip sementara bukan bagian materi belajar.

Materi belum dikalibrasi secara psikometrik atau diujicobakan pada peserta. Tingkat kesulitan merupakan estimasi penyusun dan nilai latihan bukan ambang kelulusan resmi. Batas pembacaan serta akses sumber eksternal dicatat pada katalog sumber.
