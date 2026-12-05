# Draft Laporan Proyek Sistem Berbasis Pengetahuan

> **Catatan:** File template laporan yang disebut dalam panduan dosen tidak terdapat pada dokumen dua halaman yang diunggah. Dokumen ini adalah draft isi awal, bukan klaim mengikuti template resmi. Struktur dan format perlu disesuaikan setelah template laporan diberikan.

## HALAMAN IDENTITAS

**Judul:** Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes  
**Nama aplikasi:** MalwareGuard  
**Kategori bidang permasalahan:** Diagnosis  
**Metode inferensi:** Teorema Bayes  
**Mata kuliah:** Sistem Berbasis Pengetahuan  
**Universitas:** Universitas Indraprasta PGRI

**Nama kelompok:** [ISI NAMA KELOMPOK]  
**Kelas:** [ISI KELAS]  
**Anggota dan kontribusi:**
1. [Nama anggota 1] — [Kontribusi]
2. [Nama anggota 2] — [Kontribusi]
3. [Nama anggota 3] — [Kontribusi]
4. [Tambahkan sesuai jumlah anggota]

## 1. Pendahuluan

### 1.1 Latar Belakang
Pengguna perangkat dapat menemukan gejala yang tidak biasa, seperti munculnya iklan tanpa diminta, perubahan pengaturan browser, file yang tidak dapat dibuka, atau aktivitas perangkat dan jaringan yang tidak dikenali. Gejala tersebut dapat berkaitan dengan ancaman malware, tetapi juga dapat disebabkan oleh faktor lain. Oleh karena itu, diperlukan sistem yang dapat membantu mengolah gejala menjadi dugaan awal secara terstruktur.

MalwareGuard dikembangkan sebagai prototipe Sistem Berbasis Pengetahuan yang menggunakan Teorema Bayes untuk menghitung probabilitas relatif beberapa hipotesis malware berdasarkan gejala yang dipilih pengguna.

### 1.2 Rumusan Masalah
Bagaimana menerapkan Teorema Bayes dalam aplikasi sistem berbasis pengetahuan untuk menghasilkan diagnosis awal dugaan ancaman malware berdasarkan gejala yang diamati pengguna?

### 1.3 Tujuan
1. Merancang basis pengetahuan yang berisi jenis malware, gejala, prior, dan likelihood.
2. Menerapkan perhitungan Teorema Bayes untuk mengolah gejala.
3. Menampilkan peringkat dugaan malware beserta nilai posterior dan rekomendasi tindak lanjut.

### 1.4 Batasan
MalwareGuard tidak memindai perangkat dan tidak menggantikan antivirus. Input berupa gejala yang dipilih manual oleh pengguna. Hasil merupakan estimasi berdasarkan basis pengetahuan prototipe, bukan konfirmasi infeksi.

## 2. Analisis dan Perancangan Sistem

### 2.1 Identitas Sistem
- Nama aplikasi: MalwareGuard
- Kategori masalah: Diagnosis
- Metode inferensi: Teorema Bayes
- Teknologi: Python dan Streamlit
- Penyimpanan basis pengetahuan: JSON

### 2.2 Jenis Hipotesis
1. Trojan
2. Ransomware
3. Spyware
4. Adware
5. Worm

### 2.3 Gejala
Basis pengetahuan awal terdiri dari sepuluh gejala, yaitu perangkat melambat/crash, iklan atau pop-up tanpa diminta, browser redirect, proses tak dikenal setelah menjalankan file tidak tepercaya, file terenkripsi disertai pesan tebusan, aktivitas kamera/mikrofon tidak dikenal, aktivitas jaringan meningkat, fitur keamanan nonaktif, aktivitas akun tidak dikenal, dan indikasi penyebaran program mencurigakan antarperangkat.

Daftar lengkap beserta kode E1–E10 dan nilai likelihood tersimpan dalam `data/knowledge_base.json`.

### 2.4 Alur Sistem
Pengguna membuka aplikasi, membaca disclaimer, memilih gejala, lalu sistem memeriksa kelengkapan input. Jika minimal satu gejala dipilih, sistem mengambil prior dan likelihood dari basis pengetahuan, menghitung skor tiap hipotesis, menormalisasi posterior, mengurutkan hasil, dan menampilkan dugaan serta rekomendasi.

Flowchart rinci tersedia pada `docs/flowchart.md`.

## 3. Metode Teorema Bayes

### 3.1 Rumus Dasar
P(H|E) = [P(E|H) × P(H)] / P(E)

Keterangan:
- H: hipotesis jenis malware
- E: evidence/gejala yang diamati
- P(H): prior
- P(E|H): likelihood
- P(H|E): posterior

### 3.2 Perhitungan Beberapa Gejala
Untuk beberapa gejala, prototipe menggunakan pendekatan Naive Bayes dengan asumsi independensi bersyarat:

Score(H_i) = P(H_i) × Π P(E_j|H_i)

Posterior dinormalisasi:

P(H_i|E_1,...,E_n) = Score(H_i) / Σ Score(H_k)

### 3.3 Dasar Nilai Probabilitas
Prior awal untuk lima hipotesis ditetapkan sama, yaitu 0,20, sebagai baseline prototipe. Nilai likelihood merupakan asumsi ilustratif rancangan berdasarkan kesesuaian gejala dengan karakteristik ancaman dalam referensi publik. Nilai tersebut belum divalidasi oleh pakar dan bukan frekuensi empiris dari dataset malware. Validasi oleh dosen/pakar atau kalibrasi menggunakan dataset berlabel masih diperlukan.

## 4. Implementasi

### 4.1 Teknologi
- Python sebagai bahasa pemrograman.
- Streamlit sebagai framework antarmuka web.
- JSON sebagai penyimpanan basis pengetahuan.
- Modul `core/bayes.py` sebagai mesin inferensi.

### 4.2 Fitur Aplikasi
1. Beranda dan informasi batasan aplikasi.
2. Diagnosis melalui checklist gejala.
3. Hasil diagnosis yang menampilkan peringkat hipotesis dan posterior.
4. Penjelasan ringkas metode Bayes.
5. Halaman basis pengetahuan yang menampilkan prior dan likelihood.
6. Halaman tentang aplikasi dan referensi.

### 4.3 Tangkapan Layar
[Tambahkan screenshot Beranda, halaman Diagnosis, dan Hasil setelah aplikasi dijalankan secara lokal.]

## 5. Pengujian

### 5.1 Pengujian Mesin Inferensi
Sembilan unit test awal telah dijalankan dan seluruhnya lulus. Kasus mencakup gejala khas Ransomware, Adware, Spyware, Worm, normalisasi posterior, input kosong, ID gejala tidak dikenal, gejala duplikat, dan jumlah prior yang tidak valid.

### 5.2 Contoh Hasil Skenario
| Evidence | Dugaan tertinggi | Posterior |
|---|---|---:|
| E5 — file terenkripsi dan pesan tebusan | Ransomware | 96,08% |
| E2 + E3 — pop-up dan browser redirect | Adware | 86,44% |
| E6 — aktivitas kamera/mikrofon tak dikenal | Spyware | 65,38% |
| E10 — indikasi penyebaran di jaringan | Worm | 62,07% |

Persentase tersebut merupakan posterior relatif dari lima hipotesis berdasarkan nilai prototipe, bukan probabilitas empiris perangkat terinfeksi dan bukan ukuran akurasi deteksi.

### 5.3 Batas Pengujian
Antarmuka Streamlit belum diuji langsung melalui browser. Pengujian usability dan pengukuran akurasi menggunakan dataset berlabel belum dilakukan. Rincian pemeriksaan terdapat di `docs/test-results.md`.

## 6. Kesimpulan Sementara

MalwareGuard telah memiliki rancangan sistem, basis pengetahuan awal, mesin inferensi Bayes, dan antarmuka Streamlit prototipe. Pengujian unit awal menunjukkan mesin inferensi dapat menghitung posterior dan memvalidasi input sesuai skenario uji. Namun, nilai probabilitas masih bersifat ilustratif, antarmuka perlu diuji langsung, dan hasil tidak dapat dianggap sebagai konfirmasi infeksi malware.

## 7. Saran Pengembangan
1. Meminta tinjauan dosen atau pakar terhadap daftar gejala dan nilai likelihood.
2. Menggunakan dataset malware berlabel jika ingin melakukan evaluasi empiris.
3. Melakukan uji usability dan pengujian antarmuka.
4. Memperluas basis pengetahuan dengan tetap menjaga keterlacakan sumber dan alasan nilai probabilitas.

## 8. Daftar Pustaka Awal
1. Canadian Centre for Cyber Security. *Protect Your Organization from Malware*. https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057
2. Australian Cyber Security Centre. *Learn About Malware*. https://www.cyber.gov.au/learn-about-malware
3. Australian Cyber Security Centre. *Detect and Remove Malware*. https://www.cyber.gov.au/guidance/detect-and-remove-malware
4. MITRE. *MITRE ATT&CK*. https://attack.mitre.org/techniques/

---
**Catatan pengisian akhir:** Lengkapi identitas kelompok, anggota, kontribusi, screenshot aplikasi, dan sesuaikan struktur ini dengan template resmi dosen.
