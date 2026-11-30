# Sumber, cakupan, dan penempatan soal

Pemeriksaan 30 November 2026. Paket ini khusus SKD: TWK, TIU, TKP. Materi teknis SKB Pranata Komputer tidak digabungkan sebagai soal SKD.

## Sumber lokal yang digunakan

- [Kisi-kisi dan peta belajar](../peraturan-cpns/04-kisi-kisi.md) serta [peta seluruh materi SKD](../skd-cpns-materi/02-peta-materi.md).
- [Pancasila dan konsensus](../skd-cpns-materi/03-twk-pancasila-dan-konsensus.md), [konstitusi](../skd-cpns-materi/04-twk-konstitusi-dan-tata-negara.md), [nasionalisme, integritas, bela negara](../skd-cpns-materi/05-twk-nasionalisme-integritas-bela-negara.md), dan [Bahasa Indonesia](../skd-cpns-materi/06-twk-bahasa-indonesia.md).
- [Lembaga negara](../skd-cpns-materi/14-twk-lembaga-negara.md) dan [sejarah Indonesia](../skd-cpns-materi/15-twk-sejarah-indonesia.md) untuk pendalaman TWK.
- [Verbal](../skd-cpns-materi/07-tiu-verbal.md), [numerik](../skd-cpns-materi/08-tiu-numerik.md), dan [figural](../skd-cpns-materi/09-tiu-figural.md) untuk TIU.
- [Pelayanan, jejaring, sosial budaya](../skd-cpns-materi/10-tkp-pelayanan-jejaring-sosial-budaya.md) serta [TIK, profesionalisme, anti radikalisme](../skd-cpns-materi/11-tkp-tik-profesionalisme-antiradikalisme.md) untuk TKP.

Direktori `../../cpns-2026` yang diperiksa berisi formulir lamaran, bukan bank SKD. Folder lain di Desktop tidak diperlakukan sebagai sumber tanpa relevansi materi. Dokumen referensi yang sudah ada tidak diubah.

## Rujukan daring

| Rujukan | Penggunaan |
|---|---|
| [KepmenPANRB 674/2026, naskah JDIH](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf), Lampiran I F | Peta kompetensi; sumber ini bukan asal redaksi soal susunan lokal |
| [UUD NRI 1945 pada JDIH DPR](https://jdih.dpr.go.id/index/uu1945) | Dasar kunci konstitusi, kewenangan lembaga, hak warga, simbol negara |
| [Rangkaian kelahiran Pancasila, BPIP](https://harlahpancasila.bpip.go.id/kirab-pancasila/) | Membedakan tahap 1 Juni, 22 Juni, dan 18 Agustus 1945 |
| [Sejarah Sumpah Pemuda, Museum Sumpah Pemuda](https://muspada.kemenbud.go.id/sejarah-sumpah-pemuda/) | Kongres Pemuda II dan makna bahasa persatuan |
| [EYD V, kata turunan dan gabungan kata](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/kata-turunan/) | Rujukan ejaan dan aturan gabungan kata berimbuhan |
| [Sejarah uang, Kementerian Keuangan](https://www.kemenkeu.go.id/sejarah-oeang) | Pendalaman hasil KMB dan tanggal penyerahan kedaulatan |
| [JalurASN pada commit arsip](https://github.com/RokiFauziErenJaegar/jalurasn/tree/73b0d96e392402030b158bb1200ce1fc87c7c194/src/data/soal) | Seluruh 10 paket disalin dengan lisensi MIT, termasuk pembahasan asli |

Setiap butir lokal mempunyai rujukan bab konsep dan rujukan daring. Tautan kisi-kisi pada TIU/TKP menunjukkan cakupan kompetensi; hitungan, gambar, skenario, opsi, dan bobot baru merupakan susunan editorial, bukan kutipan naskah peraturan. Soal matematika disertai langkah untuk diperiksa tanpa bergantung pada otoritas sumber.

## Pemetaan paket lokal 250 soal

Alokasi berikut untuk belajar, bukan kuota kemunculan pada CAT. Istilah fokus boleh lebih rinci; kelompok kompetensinya disimpan pada data setiap soal.

| Bidang | Kompetensi | Jumlah |
|---|---|---:|
| TWK | Empat konsensus kebangsaan | 24 |
| TWK | Nasionalisme | 9 |
| TWK | Integritas | 4 |
| TWK | Bela negara | 4 |
| TWK | Bahasa Indonesia | 9 |
| TIU | Silogisme | 14 |
| TIU | Penalaran induktif | 12 |
| TIU | Analitis | 12 |
| TIU | Berhitung | 19 |
| TIU | Deret angka | 17 |
| TIU | Perbandingan kuantitatif | 11 |
| TIU | Soal cerita | 20 |
| TIU | Serial | 15 |
| TIU | Analogi | 16 |
| TIU | Penalaran matriks | 14 |
| TKP | Pelayanan publik | 9 |
| TKP | Jejaring kerja | 8 |
| TKP | Sosial budaya | 8 |
| TKP | Adaptasi TIK | 8 |
| TKP | Profesionalisme | 9 |
| TKP | Anti radikalisme | 8 |

## Tiga bentuk penyajian dan jumlah yang benar

1. **Lokal 250:** 63 soal sebelumnya ditinjau dan dilengkapi 187 soal baru (30 TWK, 125 TIU, 32 TKP). TWK yang berbentuk pemilihan sikap kerja diganti menjadi pertanyaan konsep kebangsaan; TIU mendapat 40 ilustrasi baru dengan lima pilihan gambar dan transkripsi teks. Bobot TKP lokal mempunyai alasan per opsi.
2. **Internet terkurasi 500:** dipilih dari paket asli 01–05, opsi lokal diacak tetap. Label editorial diperbaiki berdasarkan isi yang diuji, sedangkan label asli disimpan pada `source_subtopic`. ID sumber tetap untuk penelusuran. Lihat [catatan audit](data/audit-penempatan.json).
3. **Tryout lengkap 1.100:** sepuluh paket asli masing-masing 110, tanpa pengacakan atau koreksi diam-diam pada isi sumber. [Lisensi MIT](tryout-jalurasn/LICENSE-JalurASN.txt) dan atribusi disertakan. SHA-256 pada [manifest](tryout-jalurasn/manifest.json) memverifikasi salinan sumber.

Total utama 1.350 adalah 250+1.100; 500 terkurasi tidak dihitung ulang. Pada teks sumber terdapat 1.070 pertanyaan unik setelah normalisasi huruf/spasi; gabungan dengan lokal menghasilkan 1.320 teks unik. Angka ini tidak membuktikan keunikan konsep maupun keunikan bentuk penalaran. Varian gambar dan angka tetap merupakan latihan, bukan bukti variasi soal ujian resmi.

## Kriteria penempatan

- **TWK:** pengetahuan atau pemahaman konsep kebangsaan, konstitusi, nilai, integritas, bela negara, dan bahasa. Satu kunci berdasarkan isi. Kasus penerapan nilai tidak otomatis menjadi TKP, tetapi harus jelas konsep apa yang diuji.
- **TIU:** kesimpulan logis, kekuatan bukti, batasan posisi/jadwal, hubungan angka, atau transformasi visual. Satu jawaban menurut premis dan pola.
- **TKP:** memilih respons terhadap situasi dengan lima tingkat kualitas tindakan. Pembahasan membandingkan respons, bukan menguji hafalan pasal.

Topik integritas, sosial budaya, dan kebangsaan dapat beririsan. Penempatan ditentukan oleh kompetensi dan cara penilaian, bukan sekadar ada kata ASN, rapat, atau Pancasila. Label anti radikalisme tidak diberikan hanya karena seseorang berbeda politik, menarik diri, atau mempunyai kebiasaan ibadah tertentu; perilaku demikian sendiri tidak membuktikan ajakan kekerasan.

## Batas pemeriksaan

Peninjauan 500 soal terkurasi berfokus pada penempatan kategori/submateri, pasangan soal–pembahasan, serta kekeliruan yang teridentifikasi; bukan klaim semua fakta dan bobotnya sudah diaudit substantif tuntas. Paket sumber 06–10 baru disalin dan diperiksa strukturnya. Soal sumber yang pernah disisihkan tetap ada dalam tryout lengkap dengan catatan terpisah; pembahasan aslinya dapat mengandung kesalahan.

Koreksi yang nyata antara lain rujukan huruf pengecoh setelah opsi diacak pada NET-TWK-004, arah penyerahan kedaulatan pada pembahasan KMB, penjelasan gabungan kata kerja samanya, dan penyebutan ancaman hibrida yang tidak didukung contoh. Pengantar bobot TKP di halaman TWK/TIU dihapus. Label materi seperti konstitusi dan bahasa negara juga diperbaiki.

Gambar baru memakai beragam simbol geometri—persegi, segitiga, belah ketupat, segi banyak, tanda, panah, dan outline—dengan pola rotasi, refleksi, perpindahan siklik, penambahan/penghilangan, dan operasi himpunan visual. Ini fondasi figural, belum setara kelengkapan variasi gambar kompleks CAT. Soal tidak melalui uji psikometrik dan bukan prediksi atau reproduksi soal resmi BKN.

[Indeks latihan](README.md) · [Validasi](VALIDASI.md)
