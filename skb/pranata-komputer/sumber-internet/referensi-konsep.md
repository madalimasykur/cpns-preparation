# Referensi konsep bank soal

[Indeks sumber](README.md) | [Bank orisinal](../bank-soal-orisinal/README.md)

Rujukan menunjukkan tempat mempelajari konsep, bukan sumber kutipan soal. Skenario, pilihan, perhitungan, serta pembahasan disusun untuk latihan. Hubungan ke bidang resmi R1 adalah pemetaan penyusun, bukan klaim setiap subtopik tercantum eksplisit dalam surat. Sumber dengan URL `current` dapat berganti versi; soal khusus PostgreSQL menyebut platformnya.

## Panduan lokal

Panduan lokal adalah bahan belajar penyusun yang telah ada di folder, bukan publikasi pemerintah. Referensi resminya perlu dibaca menurut konteks, versi, dan cakupannya.

| ID | Dokumen lokal | Konsep yang dipakai |
|---|---|---|
| L13 | [Enterprise dan arsitektur](../../../panduan-jabatan/pranata-komputer/13-enterprise-it-and-architecture.md) | Kapabilitas, baseline, target, portofolio, biaya, keputusan |
| L14 | [Manajemen layanan](../../../panduan-jabatan/pranata-komputer/14-it-service-management.md) | Katalog, permintaan, insiden, perubahan, mutu layanan |
| L15 | [Audit TI](../../../panduan-jabatan/pranata-komputer/15-it-audit-and-assurance.md) | Kriteria, bukti, independensi, tindak lanjut |
| L16 | [Pengelolaan data](../../../panduan-jabatan/pranata-komputer/16-data-governance-and-management.md) | Model, kualitas, metadata, lineage, SQL |
| L17 | [Risiko TI](../../../panduan-jabatan/pranata-komputer/17-it-risk-management.md) | Konteks, kontrol, perlakuan, pemilik risiko |
| L18 | [Keamanan dan privasi](../../../panduan-jabatan/pranata-komputer/18-iso-security-privacy-and-ai.md) | Tujuan, kontrol, privasi; bukan kutipan klausul standar berbayar |
| L20 | [Siklus hidup sistem](../../../panduan-jabatan/pranata-komputer/20-project-management-and-system-lifecycle.md) | Kebutuhan, rancangan, pengujian, rilis |
| L21 | [Operasi dan pemulihan](../../../panduan-jabatan/pranata-komputer/21-operations-backup-and-disaster-recovery.md) | Infrastruktur, kapasitas, backup, failover |
| L22 | [Pengujian keamanan dan respons](../../../panduan-jabatan/pranata-komputer/22-security-testing-monitoring-and-response.md) | Akses, insiden, log, bukti |
| L23 | [Workbook terpadu](../../../panduan-jabatan/pranata-komputer/23-integrated-practice-workbook.md) | Struktur latihan kasus dan keluaran kerja |

## Referensi primer tambahan

Tautan di bawah berhasil dibuka pada penelusuran tambahan kecuali catatan spesifik menyatakan batas lain. Pembacaan berfokus pada bagian yang relevan, bukan audit lengkap setiap standar. Tidak ada klaim kepatuhan atau sertifikasi dari pemakaian referensi ini.

| ID | Penerbit dan tautan | Bagian atau kegunaan |
|---|---|---|
| N01 | [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) | CHECK, NOT NULL, primary key, foreign key, uniqueness |
| N02 | [PostgreSQL Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | Read Committed dan kegagalan serialisasi |
| N03 | [PostgreSQL Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | Rencana query dan eksekusi aktual ANALYZE |
| N04 | [PostgreSQL SQL Dump](https://www.postgresql.org/docs/current/backup-dump.html) | Dump database, restore, objek global |
| N05 | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Hash password, salt, biaya komputasi; angka parameter tidak dijadikan hafalan |
| N06 | [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Konteks kejadian, pengecualian rahasia, proteksi log |
| N07 | [Google SRE Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | Golden signals, indikator pengguna, mutu alarm |
| N08 | [Google SRE Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | Error budget dan burn rate; angka soal dihitung mandiri |
| N09 | [IETF RFC 9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) | Direktif no-cache, khususnya bagian 5.2.2.4 |
| N10 | [Microsoft Learn TCP IP addressing and subnetting](https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/tcpip-addressing-and-subnetting) | IPv4, mask, batas jaringan, diagnosis; istilah classful historis tidak menggantikan CIDR |
| N11 | [IETF RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html) | Blok alamat privat bagian 3 |
| N12 | [IETF RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) | Konsep DNS, caching, TTL; detail implementasi mengikuti platform dan pembaruan yang berlaku |
| N13 | [IETF RFC 9293 TCP](https://www.rfc-editor.org/rfc/rfc9293.html) | Stream berurutan dan mekanisme transport TCP |
| N14 | [IETF RFC 9525 Service Identity in TLS](https://www.rfc-editor.org/rfc/rfc9525.html) | Representasi dan pemeriksaan identitas layanan |
| N15 | [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) | Encoding sesuai konteks dan sanitasi HTML |
| N16 | [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | Pembatasan tujuan URL dan akses jaringan server |
| N17 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Validasi, penyimpanan, nama internal, kontrol akses |
| N18 | [W3C WAI Labeling Controls](https://www.w3.org/WAI/tutorials/forms/labels/) | Label programatik dan keterbatasan placeholder |
| N19 | [ISACA COBIT overview](https://www.isaca.org/resources/cobit) | Orientasi tata kelola dan manajemen; tidak mereproduksi isi buku atau soal sertifikasi |
| N20 | [BMKG Pengumuman SKB 2021](https://content.bmkg.go.id/wp-content/uploads/PENGUMUMAN-JADWAL-SKB-CPNS-BMKG-2021.pdf) | Lampiran materi historis; pengayaan cakupan, bukan format seleksi instansi/tahun lain |
| N21 | [Python Tutorial Data Structures](https://docs.python.org/3/tutorial/datastructures.html) | Contoh stack LIFO dan antrean FIFO; penggunaan Python bukan syarat ujian |
| N22 | [QGIS Raster Data](https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/raster_data.html) | Raster, sel/piksel, perbedaan representasi vektor |
| N23 | [W3C SVG Introduction](https://www.w3.org/TR/SVG2/intro.html) | Representasi bentuk vektor dan grafik dua dimensi |

Untuk N20, rincian yang relevan mencakup layanan, basis data, audit, jaringan, infrastruktur, analisis sistem, pengolahan data, GIS, dan multimedia. Rincian historis itu membantu menyusun latihan lebih luas tetapi tidak menggantikan acuan 2024 atau pengumuman formasi yang berlaku.

Pencarian juga membuka [halaman NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) sebagai sumber pengayaan risiko; tidak ada klaim membaca semua publikasi turunannya. Halaman TOGAF utama mengembalikan 403 pada alat pencarian. Untuk arsitektur, gunakan panduan lokal sebagai penalaran latihan dan referensi penerbit yang dapat diakses, tanpa mengklaim kutipan penuh standar.
