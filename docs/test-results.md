# Hasil dan Rencana Pengujian MalwareGuard

## 1. Status pengujian
Dokumen ini memisahkan pengujian yang sudah dilaporkan dari pengujian yang masih harus dilakukan. Jangan mengubah status menjadi lulus sebelum benar-benar dijalankan dan dicatat.

## 2. Unit test mesin inferensi
Sembilan unit test dilaporkan lulus pada pengujian lokal sebelumnya.

| No. | Kasus | Hasil yang diharapkan | Status |
|---:|---|---|---|
| 1 | E5 | Ransomware menjadi peringkat pertama | Lulus pada unit test |
| 2 | E2 + E3 | Adware menjadi peringkat pertama | Lulus pada unit test |
| 3 | E6 | Spyware menjadi peringkat pertama | Lulus pada unit test |
| 4 | E10 | Worm menjadi peringkat pertama | Lulus pada unit test |
| 5 | Normalisasi | Total posterior = 1 | Lulus pada unit test |
| 6 | Input kosong | Ditolak dengan ValueError | Lulus pada unit test |
| 7 | ID gejala tidak dikenal | Ditolak dengan ValueError | Lulus pada unit test |
| 8 | Gejala duplikat | Ditolak dengan ValueError | Lulus pada unit test |
| 9 | Jumlah prior tidak valid | Ditolak dengan KnowledgeBaseError | Lulus pada unit test |

Perintah untuk mengulang:
```bash
python -m unittest discover -s tests -v
```

## 3. Skenario output prototipe
Dengan prior seragam 0,20 dan likelihood versi basis pengetahuan saat ini:

| Evidence | Dugaan tertinggi | Posterior |
|---|---|---:|
| E5 | Ransomware | 96,08% |
| E2 + E3 | Adware | 86,44% |
| E6 | Spyware | 65,38% |
| E10 | Worm | 62,07% |

Nilai ini merupakan hasil model dari asumsi prototipe, bukan ukuran akurasi atau probabilitas empiris infeksi.

## 4. Uji fungsional manual melalui browser
Pengguna telah mengonfirmasi aplikasi berhasil dijalankan secara lokal. Tabel berikut perlu diisi setelah setiap langkah diuji di browser.

| ID | Langkah uji | Hasil yang diharapkan | Hasil aktual / bukti | Status |
|---|---|---|---|---|
| UI-01 | Buka Beranda | Judul, ringkasan, dan disclaimer tampil | Belum dicatat | Belum diuji |
| UI-02 | Buka Diagnosis tanpa memilih gejala, tekan proses | Pesan validasi tampil; tidak ada hasil lama yang menyesatkan | Belum dicatat | Belum diuji |
| UI-03 | Pilih E5 dan proses | Ransomware berada di peringkat pertama | Belum dicatat | Belum diuji |
| UI-04 | Pilih E2 dan E3 lalu proses | Adware berada di peringkat pertama | Belum dicatat | Belum diuji |
| UI-05 | Pilih E6 lalu proses | Spyware berada di peringkat pertama | Belum dicatat | Belum diuji |
| UI-06 | Pilih E10 lalu proses | Worm berada di peringkat pertama | Belum dicatat | Belum diuji |
| UI-07 | Ubah pilihan setelah hasil muncul | Aplikasi meminta diagnosis diproses ulang | Belum dicatat | Belum diuji |
| UI-08 | Buka Metode Bayes | Rumus dan asumsi tampil terbaca | Belum dicatat | Belum diuji |
| UI-09 | Buka Basis Pengetahuan | Daftar hipotesis, gejala, prior, likelihood tampil | Belum dicatat | Belum diuji |
| UI-10 | Buka Tentang | Deskripsi dan tautan referensi tampil | Belum dicatat | Belum diuji |

## 5. Uji perhitungan manual
Gunakan `docs/bayes-worked-example.md` untuk menghitung skenario E5. Cocokkan angka hasil hitung manual dengan hasil aplikasi. Catat selisih pembulatan bila ada.

## 6. Batas pengujian
- Pengujian unit memvalidasi perilaku kode pada input tertentu, bukan kemampuan mendeteksi malware nyata.
- Belum ada dataset berlabel untuk menghitung accuracy, precision, recall, F1-score, atau confusion matrix.
- Belum dilakukan uji usability formal dengan responden.
- Prior dan likelihood masih asumsi ilustratif dan memerlukan tinjauan pakar/dosen.
- Pengguna telah mengonfirmasi aplikasi bisa berjalan lokal, tetapi belum semua UI test dibuktikan.

## 7. Format bukti yang disarankan
Simpan screenshot dengan nama:
- `01-home.png`
- `02-diagnosis-empty.png`
- `03-diagnosis-ransomware-e5.png`
- `04-diagnosis-adware-e2-e3.png`
- `05-bayes-method.png`
- `06-knowledge-base.png`
- `07-unit-test-terminal.png`

Letakkan bukti di folder `docs/evidence/` bila nanti ditambahkan ke repository. Pastikan screenshot tidak memuat data pribadi.
