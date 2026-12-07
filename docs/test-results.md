# Hasil Pemeriksaan Awal MalwareGuard

## Cakupan
Pemeriksaan ini memvalidasi logika perhitungan Bayes dan skenario gejala yang telah dirancang. Ini belum merupakan uji akurasi terhadap dataset malware nyata.

## Pemeriksaan unit mesin inferensi
Sembilan kasus uji logika diperiksa:
1. Gejala E5 menghasilkan Ransomware sebagai peringkat pertama.
2. Kombinasi E2 dan E3 menghasilkan Adware sebagai peringkat pertama.
3. Gejala E6 menghasilkan Spyware sebagai peringkat pertama.
4. Gejala E10 menghasilkan Worm sebagai peringkat pertama.
5. Jumlah posterior seluruh hipotesis = 1.
6. Input tanpa gejala ditolak.
7. ID gejala yang tidak dikenal ditolak.
8. Gejala duplikat ditolak.
9. Jumlah prior yang tidak valid ditolak.

**Hasil:** 9 dari 9 pemeriksaan logika lulus pada pengujian mesin inferensi.

## Contoh hasil skenario
Dengan prior seragam 0,20 dan likelihood pada basis pengetahuan versi awal:

| Evidence | Dugaan peringkat pertama | Posterior |
|---|---|---:|
| E5 — file terenkripsi dan pesan tebusan | Ransomware | 96,08% |
| E2 + E3 — pop-up dan browser redirect | Adware | 86,44% |
| E6 — aktivitas kamera/mikrofon tak dikenal | Spyware | 65,38% |
| E10 — indikasi penyebaran di jaringan | Worm | 62,07% |

Angka di atas adalah output model dari asumsi likelihood prototipe, bukan probabilitas empiris atau ukuran akurasi sistem.

## Batas validasi
- Sintaks sumber antarmuka Streamlit telah diperiksa.
- Pengguna telah mengonfirmasi aplikasi Streamlit berhasil dijalankan secara lokal. Pengujian fungsional menyeluruh terhadap seluruh interaksi dan skenario masih perlu dilakukan.
- Belum dilakukan pengujian usability yang terstruktur dengan beberapa pengguna.
- Belum ada dataset berlabel untuk mengukur akurasi, precision, recall, atau confusion matrix.
- Nilai prior dan likelihood masih perlu ditinjau bersama dosen/pakar.

## Menjalankan pengujian di komputer pengembang
```bash
python -m unittest discover -s tests -v
```

## Menjalankan aplikasi
```bash
pip install -r requirements.txt
streamlit run app.py
```
