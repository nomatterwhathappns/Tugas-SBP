# Flowchart MalwareGuard

Flowchart ini menggambarkan alur aplikasi yang sudah dirancang pada tahap awal. Kode Mermaid dapat dirender langsung di GitHub.

```mermaid
flowchart TD
    A([Mulai]) --> B[Pengguna membuka MalwareGuard]
    B --> C[Menampilkan beranda dan disclaimer]
    C --> D[Pengguna membuka menu Diagnosis]
    D --> E[Menampilkan daftar gejala]
    E --> F[Pengguna memilih gejala yang diamati]
    F --> G{Minimal satu gejala dipilih?}
    G -- Tidak --> H[Tampilkan pesan: pilih minimal satu gejala]
    H --> E
    G -- Ya --> I[Ambil prior dan likelihood dari basis pengetahuan]
    I --> J[Hitung skor tiap hipotesis dengan Teorema Bayes]
    J --> K[Normalisasi posterior]
    K --> L[Urutkan hipotesis berdasarkan posterior]
    L --> M[Tampilkan hasil, gejala pendukung, dan rekomendasi]
    M --> N{Pengguna ingin diagnosis ulang?}
    N -- Ya --> E
    N -- Tidak --> O([Selesai])
```

## Keterangan proses
1. **Input:** satu atau lebih gejala yang dipilih secara manual oleh pengguna.
2. **Basis pengetahuan:** lima hipotesis malware, prior, serta likelihood setiap gejala.
3. **Proses inferensi:** skor dihitung dengan pendekatan Naive Bayes dan dinormalisasi.
4. **Output:** urutan dugaan, nilai posterior, gejala yang dipilih, dan rekomendasi defensif.
5. **Validasi input:** sistem tidak memproses diagnosis jika pengguna belum memilih gejala.

## Batasan
Aplikasi tidak melakukan pemindaian perangkat. Hasil merupakan estimasi berbasis gejala dan asumsi probabilitas prototipe, bukan konfirmasi infeksi.
