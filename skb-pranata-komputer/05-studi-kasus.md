# 05 Studi kasus dan latihan praktik

[Indeks](README.md) | [Pembahasan soal](04-kunci-dan-pembahasan.md) | [Rencana belajar](06-rencana-belajar.md)

Kasus, durasi, dan rubrik merupakan latihan mandiri, bukan materi/rubrik resmi. Tidak berarti formasi yang dituju pasti menyelenggarakan praktik atau wawancara.

## Kasus 1 Menyatukan layanan antarunit

**Bidang:** IT Enterprise. **Waktu:** 25 menit.

Tiga unit mengelola pengaduan pada aplikasi berbeda. Masyarakat harus mengirim data yang sama berulang kali. Pimpinan menginginkan satu pintu layanan, tetapi anggaran hanya cukup untuk perubahan bertahap.

**Tugas:** Buat satu halaman rekomendasi yang memuat masalah, pilihan solusi, data yang diperlukan, risiko, penanggung jawab, indikator hasil, dan tiga tahap pelaksanaan.

**Pedoman pembahasan:** Petakan perjalanan pengguna dan proses saat ini; cek sistem yang dapat dimanfaatkan. Bandingkan integrasi, konsolidasi, dan penggantian terhadap biaya, manfaat, migrasi, dan ketergantungan. Sepakati pemilik layanan serta definisi data. Mulai pilot terukur, lanjutkan integrasi bertahap, lalu evaluasi penghentian sistem lama setelah verifikasi migrasi. Ukur berkurangnya input berulang dan waktu penanganan, bukan hanya jumlah aplikasi selesai.

**Rubrik 10 poin:** kebutuhan 2; perbandingan opsi 2; risiko dan pemilik 2; tahap dengan dependensi 2; indikator 2.

## Kasus 2 Pemulihan portal

**Bidang:** Layanan TI. **Waktu:** 20 menit.

Portal tidak tersedia pukul 09.00. Backup terakhir yang telah diuji dapat dipulihkan sampai titik 08.30. Target RTO 2 jam dan RPO 15 menit. Belum ada bukti data lebih baru dapat dipulihkan.

**Tugas:** Tentukan batas pemulihan, evaluasi titik data, dan susun lima tindakan penanganan.

**Pedoman pembahasan:** Target pulih paling lambat pukul 11.00. Titik 08.30 memberi potensi kehilangan data 30 menit sebelum gangguan, melebihi RPO 15 menit. Menyala sebelum 11.00 saja belum memenuhi kedua target. Koordinasikan insiden; periksa dampak dan bukti; nilai opsi pemulihan; jalankan pemulihan yang disetujui dan validasi data/fungsi; komunikasikan kesenjangan serta lanjutkan perbaikan. Jika ada transaction log/replika, periksa keterpakaiannya; jangan mengasumsikan data itu pasti tersedia.

**Rubrik 10 poin:** RTO 2; kesenjangan RPO 2; tindakan realistis 2; validasi 2; komunikasi/tindak lanjut 2.

## Kasus 3 Laporan permohonan per unit

**Bidang:** Data. **Waktu:** 30 menit.

Skema latihan: `unit(id, nama)` dan `permohonan(id, unit_id, status)`. ID adalah primary key; unit_id merujuk unit.id. Data unit: `(1, A), (2, B), (3, C)`. Permohonan: `(101, 1, selesai), (102, 1, proses), (103, 2, selesai)`.

**Tugas:** Tulis query semua unit beserta jumlah permohonan selesai, termasuk unit tanpa permohonan. Jelaskan risiko filter status pada WHERE.

**Contoh jawaban:**

```sql
SELECT u.id, u.nama, COUNT(p.id) AS jumlah_selesai
FROM unit AS u
LEFT JOIN permohonan AS p
  ON p.unit_id = u.id
 AND p.status = 'selesai'
GROUP BY u.id, u.nama
ORDER BY u.id;
```

Hasil: A=1, B=1, C=0. Jika `p.status = 'selesai'` dipindah ke WHERE, baris tanpa pasangan memiliki status NULL dan tidak lolos filter. `COUNT(p.id)` menghitung pasangan yang ada. Dasar join: [T2](01-dasar-resmi-dan-sumber.md).

**Rubrik 10 poin:** seluruh unit 2; filter 2; agregasi 2; hasil 2; penjelasan NULL/filter 2.

## Kasus 4 Akses dokumen lintas pengguna

**Bidang:** Risiko TI. **Waktu:** 25 menit.

Petugas A dapat mengunduh dokumen unit B dengan mengganti ID URL. Token valid. Dokumen mengandung data pribadi dan log belum lengkap.

**Tugas:** Tulis ringkasan insiden, pembatasan dampak, perbaikan, kebutuhan bukti, dan kriteria verifikasi.

**Pedoman pembahasan:** Identifikasi kegagalan otorisasi objek. Batasi jalur terdampak melalui kewenangan yang tepat dan pertahankan bukti. Periksa pelaku, objek, waktu, serta tindakan; batasi pengumpulan data sensitif. Terapkan otorisasi server berdasarkan identitas, peran, unit, objek, dan aksi. Uji akses sah dan lintas pengguna/unit pada daftar, unduh, serta modifikasi. Eskalasi kepada penanggung jawab keamanan/data untuk penilaian dampak dan kewajiban yang berlaku; jangan mengarang tenggat pemberitahuan. ID acak/tombol tersembunyi tidak menggantikan otorisasi [T4](01-dasar-resmi-dan-sumber.md).

**Rubrik 10 poin:** sebab 2; pembatasan dampak 2; desain kontrol 2; bukti/eskalasi 2; uji positif/negatif 2.

## Kasus 5 Gangguan antarsegmen

**Bidang:** Infrastruktur. **Waktu:** 25 menit.

Aplikasi VLAN 10 tidak dapat menghubungi database VLAN 20 setelah perubahan firewall. DNS benar. Port database dapat diakses dari segmen administrator, tetapi belum diuji dari host aplikasi.

**Tugas:** Susun diagnosis dan pemulihan tanpa membuka semua port.

**Pedoman pembahasan:** Catat waktu perubahan serta dampak. Periksa rute dan koneksi dari sumber aplikasi ke host/port database; hasil segmen admin bukan bukti jalur aplikasi. Periksa log hit/drop serta urutan aturan; periksa listening/bind address database bila perlu. Terapkan aturan minimum atau rollback yang disetujui berdasarkan bukti. Verifikasi transaksi aplikasi, pemantauan, dan catatan perubahan. Jangan mematikan firewall sebagai solusi permanen.

**Rubrik 10 poin:** sumber uji 2; hipotesis berurutan 2; log 2; pemulihan terkendali 2; validasi/catatan 2.

## Kasus 6 Portal informasi dan unduhan

**Bidang:** Sistem informasi dan multimedia. **Waktu:** 30 menit.

Portal publik memiliki infografik prosedur dan tombol unduh berkas pribadi. Gambar besar memperlambat akses seluler. Tim akan merilis perubahan.

**Tugas:** Buat enam kriteria penerimaan dan kasus uji aksesibilitas, kinerja, keamanan, serta regresi.

**Pedoman pembahasan:** Contoh: prosedur memiliki padanan teks bermakna; tombol memiliki nama aksi yang dapat diakses; navigasi inti dapat memakai keyboard; batas kinerja menetapkan perangkat/jaringan/dataset/metrik; unduhan pribadi memeriksa otorisasi server; alur lama tetap berjalan. Optimalkan dimensi, format, dan kompresi menurut mutu yang diperlukan, lalu ukur. Uji pengguna sah, unit lain, tanpa login, jaringan lambat, serta regresi alur utama. Gambar informatif/fungsional: [T7](01-dasar-resmi-dan-sumber.md); otorisasi: T4.

**Rubrik 10 poin:** aksesibilitas 2; kinerja terukur 2; otorisasi 2; cakupan uji 2; regresi/bukti 2.
