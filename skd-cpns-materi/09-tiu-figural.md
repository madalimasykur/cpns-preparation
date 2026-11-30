# 09 — TIU figural: serial, analogi, dan matriks

Figural menguji hubungan visual. Jangan hanya menghafal bentuk; identifikasi perubahan **atribut**. Bentuk yang berbeda dapat mengikuti aturan yang sama.

## Atribut yang diperiksa

| Atribut | Pertanyaan pemeriksaan |
|---|---|
| Posisi | Apakah objek bergeser kiri/kanan/atas/bawah atau mengelilingi titik? |
| Orientasi | Apakah berputar 45°, 90°, 180°, searah atau berlawanan jarum jam? |
| Pencerminan | Apakah sisi kiri-kanan atau atas-bawah tertukar? |
| Jumlah | Apakah unsur bertambah, berkurang, atau dijumlahkan? |
| Isian | Apakah kosong, arsiran, dan penuh berganti dengan pola tertentu? |
| Ukuran | Apakah membesar/mengecil atau bertukar ukuran? |
| Bentuk | Apakah lingkaran menjadi segitiga lalu persegi? |
| Hubungan unsur | Apakah unsur digabung, dihilangkan, atau dipertahankan? |

## 1. Serial

Serial meminta kelanjutan rangkaian. Contoh `↑ → ↓ ← ?` menunjukkan rotasi 90° searah jarum jam; jawabannya `↑`. Jika terdapat titik kecil dan segitiga dalam satu gambar, keduanya mungkin mengikuti aturan berbeda. Periksa tiap atribut secara terpisah.

Pola selang-seling juga mungkin: gambar posisi ganjil berputar, sedangkan posisi genap berubah isian. Jangan membuat aturan berdasarkan dua gambar saja; uji pada seluruh rangkaian.

## 2. Analogi figural

Bentuk umumnya A:B = C:?. Temukan transformasi A menjadi B, lalu terapkan **transformasi yang sama** pada C.

Contoh: `↑ : → = ← : ?`. Transformasi pertama rotasi 90° searah jarum jam, sehingga `←` menjadi `↑`. Salah memilih `↓` biasanya terjadi karena arah rotasi berubah pada pasangan kedua.

Bedakan rotasi dan refleksi. Pada panah tunggal, hasil dua transformasi bisa tampak sama. Bentuk asimetris dengan titik di salah satu sisi lebih baik untuk membedakannya. Saat melihat gambar, ikuti posisi satu ciri unik; jangan hanya orientasi bentuk besar.

## 3. Penalaran matriks

Matriks berupa kotak 2×2 atau 3×3 dengan satu bagian kosong. Hubungan dapat berlaku per baris dan per kolom. Cari aturan yang menjelaskan bagian yang sudah lengkap, lalu terapkan pada bagian yang hilang.

Contoh jumlah unsur:

```text
●       ●●       ●●●
●●      ●●●      ●●●●●
●●●     ●●●●     ?
```

Di tiap baris, kolom ketiga memuat jumlah unsur kolom pertama dan kedua. Baris terakhir membutuhkan tujuh titik. Jangan langsung menyimpulkan penambahan satu tiap kolom karena baris kedua tidak cocok.

### Operasi visual

- **Gabungan:** semua unsur dari dua gambar muncul pada gambar hasil.
- **Irisan:** hanya unsur yang terdapat di kedua gambar dipertahankan.
- **Selisih simetris/XOR:** unsur yang terdapat tepat di salah satu gambar dipertahankan, sedangkan yang sama dihapus.

Contoh dengan simbol geometri: A mempunyai segitiga di kiri dan belah ketupat di tengah; B mempunyai belah ketupat di tengah dan persegi di kanan. Gabungan menghasilkan ketiganya, irisan mempertahankan belah ketupat, dan XOR mempertahankan segitiga serta persegi. Jangan memilih operasi sebelum memeriksa baris/kolom lengkap.

## Langkah penyelesaian

1. Inventaris atribut, mulai dari jumlah dan orientasi yang mudah diperiksa.
2. Buat dugaan satu aturan sederhana.
3. Uji pada semua pasangan atau baris lengkap.
4. Jika tidak cukup, tambahkan aturan kedua untuk atribut lain.
5. Eliminasi opsi yang melanggar salah satu atribut.

Paket latihan gambar menggunakan simbol geometri bervariasi, kisi, pilihan SVG, serta transkripsi teks agar dapat dipelajari dari preview Markdown maupun pembaca layar. Simbol meliputi bentuk penuh/outline, poligon, tanda, dan panah. Latihan ini masih berfokus pada pola posisi dan operasi; bentuk bertumpuk, arsiran kompleks, dan perubahan beberapa atribut sekaligus dapat ditambahkan sebagai tingkat lanjut.

[Daftar isi](README.md) · [Soal TIU](../skd-cpns-soal-pembahasan/03-soal-tiu.md)
