# Checklist Uji Fungsional Manual MalwareGuard

## Persiapan
- [ ] Unduh versi terbaru repository.
- [ ] Aktifkan virtual environment.
- [ ] Install dependensi dari `requirements.txt`.
- [ ] Jalankan `streamlit run app.py`.
- [ ] Buka alamat lokal Streamlit.
- [ ] Siapkan folder screenshot bukti.

## Skenario pengujian
| ID | Langkah | Ekspektasi | Status / catatan |
|---|---|---|---|
| UI-01 | Buka Beranda | Judul, ringkasan, dan disclaimer terlihat | Belum diuji |
| UI-02 | Buka Diagnosis lalu tekan Proses tanpa memilih gejala | Pesan validasi muncul dan tidak ada hasil diagnosis baru | Belum diuji |
| UI-03 | Pilih E5 saja lalu proses | Ransomware berada di peringkat pertama, sekitar 96,08% | Belum diuji |
| UI-04 | Pilih E2 dan E3 lalu proses | Adware berada di peringkat pertama, sekitar 86,44% | Belum diuji |
| UI-05 | Pilih E6 saja lalu proses | Spyware berada di peringkat pertama, sekitar 65,38% | Belum diuji |
| UI-06 | Pilih E10 saja lalu proses | Worm berada di peringkat pertama, sekitar 62,07% | Belum diuji |
| UI-07 | Setelah hasil tampil, ubah checklist tanpa menekan proses | Pesan bahwa pilihan berubah dan hasil perlu diperbarui muncul | Belum diuji |
| UI-08 | Buka Metode Bayes | Rumus, arti variabel, dan asumsi tampil | Belum diuji |
| UI-09 | Buka Basis Pengetahuan | Lima hipotesis, sepuluh gejala, prior dan likelihood terlihat | Belum diuji |
| UI-10 | Buka Tentang | Penjelasan dan referensi dapat dibuka | Belum diuji |

## Setelah pengujian
- [ ] Isi status berdasarkan hasil nyata, jangan menandai lulus sebelum dicoba.
- [ ] Simpan screenshot tiap skenario.
- [ ] Catat error lengkap jika ada.
- [ ] Jalankan ulang unit test: `python -m unittest discover -s tests -v`.
- [ ] Cocokkan skenario E5 dengan contoh perhitungan manual di `bayes-worked-example.md`.

## Catatan hasil aktual
Tanggal pengujian: [ISI]  
Versi/commit aplikasi: [ISI]  
Perangkat dan browser: [ISI]  
Penguji: [ISI]  
Temuan: [ISI HASIL NYATA, TERMASUK ERROR JIKA ADA]
