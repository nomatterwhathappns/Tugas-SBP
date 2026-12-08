# Draft Laporan Proyek Sistem Berbasis Pengetahuan

> **Status dokumen:** draft isi teknis. Template laporan resmi tidak terdapat pada file panduan dua halaman yang diterima. Struktur, margin, jenis huruf, urutan bab, dan halaman awal harus disesuaikan setelah template dosen tersedia. Jangan menganggap dokumen ini sebagai laporan final siap kumpul.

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
1. [Nama anggota 1] — [Tugas dan kontribusi nyata]
2. [Nama anggota 2] — [Tugas dan kontribusi nyata]
3. [Nama anggota 3] — [Tugas dan kontribusi nyata]
4. [Tambahkan/hapus sesuai anggota sebenarnya]

---

## BAB I. PENDAHULUAN

### 1.1 Latar Belakang
Malware merupakan perangkat lunak atau kode berbahaya yang dapat digunakan untuk mencuri informasi, mengganggu perangkat, mengenkripsi data, memantau aktivitas, maupun menyebar ke perangkat lain. Gejala yang dapat diamati pengguna antara lain aktivitas akun yang tidak dikenal, program baru yang mencurigakan, perangkat melambat atau crash, browser melakukan pengalihan, pop-up tidak wajar, serta file yang tidak dapat diakses. Namun, gejala-gejala tersebut tidak selalu disebabkan malware dan tidak dapat berdiri sendiri sebagai bukti infeksi.

Diperlukan suatu sistem yang dapat membantu mengolah gejala yang diamati menjadi dugaan awal secara terstruktur. MalwareGuard dikembangkan sebagai prototipe Sistem Berbasis Pengetahuan yang menerapkan Teorema Bayes untuk menghitung dan mengurutkan hipotesis jenis malware berdasarkan gejala yang dipilih pengguna.

### 1.2 Rumusan Masalah
Bagaimana menerapkan Teorema Bayes pada aplikasi Sistem Berbasis Pengetahuan untuk menghasilkan diagnosis awal dugaan ancaman malware berdasarkan gejala yang diamati pengguna?

### 1.3 Tujuan
1. Merancang basis pengetahuan yang terdiri atas jenis malware, gejala, prior, dan likelihood.
2. Mengimplementasikan Teorema Bayes untuk mengolah evidence yang dipilih pengguna.
3. Menghasilkan peringkat dugaan malware beserta nilai posterior dan rekomendasi tindak lanjut.
4. Menyediakan aplikasi prototipe yang mudah digunakan dan menjelaskan keterbatasan hasilnya.

### 1.4 Manfaat
- Membantu pengguna memahami hubungan gejala perangkat dengan beberapa kategori ancaman malware.
- Menjadi media pembelajaran penerapan Teorema Bayes pada Sistem Berbasis Pengetahuan.
- Menyediakan hasil perhitungan yang transparan untuk dipelajari dan diverifikasi.

### 1.5 Batasan Masalah
1. Pengguna memilih gejala secara manual.
2. Aplikasi tidak memindai file, proses, registry, jaringan, maupun perangkat.
3. Hipotesis yang digunakan terbatas pada Trojan, Ransomware, Spyware, Adware, dan Worm.
4. Prior dan likelihood pada versi prototipe masih berupa asumsi ilustratif yang belum divalidasi pakar atau dataset.
5. Hasil merupakan posterior relatif di antara hipotesis yang tersedia, bukan kepastian atau konfirmasi perangkat terinfeksi.
6. Perhitungan beberapa evidence menggunakan asumsi independensi bersyarat (Naive Bayes).

---

## BAB II. LANDASAN TEORI

### 2.1 Sistem Berbasis Pengetahuan
Sistem Berbasis Pengetahuan memanfaatkan pengetahuan yang direpresentasikan secara terstruktur untuk membantu menyelesaikan permasalahan pada domain tertentu. Dalam MalwareGuard, pengetahuan direpresentasikan sebagai daftar hipotesis malware, gejala, prior, dan likelihood. Mesin inferensi mengolah evidence yang dimasukkan pengguna untuk menghasilkan kesimpulan berupa peringkat hipotesis.

### 2.2 Malware
Malware adalah perangkat lunak berbahaya yang dapat digunakan untuk merusak sistem, mencuri data, memantau aktivitas, atau mengganggu ketersediaan data dan layanan. Malware memiliki beragam jenis dan kemampuan. Satu insiden dapat melibatkan lebih dari satu teknik atau kemampuan, sehingga klasifikasi dalam aplikasi ini merupakan penyederhanaan untuk kebutuhan prototipe.

### 2.3 Teorema Bayes
Teorema Bayes menghitung probabilitas suatu hipotesis setelah evidence diketahui:

P(H|E) = [P(E|H) × P(H)] / P(E)

Keterangan:
- H: hipotesis yang dinilai.
- E: evidence atau gejala yang diamati.
- P(H): probabilitas awal (prior).
- P(E|H): probabilitas evidence jika hipotesis benar (likelihood).
- P(H|E): probabilitas hipotesis setelah evidence dipertimbangkan (posterior).
- P(E): probabilitas evidence.

### 2.4 Pendekatan Beberapa Evidence
Untuk beberapa evidence, prototipe menggunakan pendekatan Naive Bayes dengan asumsi independensi bersyarat:

Score(H_i) = P(H_i) × Π P(E_j|H_i)

Posterior dinormalisasi terhadap seluruh hipotesis:

P(H_i|E_1,...,E_n) = Score(H_i) / Σ Score(H_k)

Asumsi independensi bersyarat menyederhanakan perhitungan. Dalam kondisi nyata, beberapa gejala dapat saling berkaitan. Gejala yang tidak dipilih tidak diperlakukan sebagai evidence negatif.

---

## BAB III. ANALISIS DAN PERANCANGAN

### 3.1 Identitas Sistem
- Nama: MalwareGuard
- Judul: Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes
- Kategori masalah: Diagnosis
- Platform: Python dan Streamlit
- Penyimpanan basis pengetahuan: JSON

### 3.2 Pengguna Sistem
Pengguna merupakan pemilik atau pengguna perangkat yang mengamati gejala tidak biasa. Pengguna memilih gejala yang benar-benar diamati. Aplikasi tidak mengambil data perangkat secara otomatis.

### 3.3 Hipotesis Malware
| Kode | Jenis | Ringkasan karakteristik |
|---|---|---|
| H1 | Trojan | Menyamar sebagai program sah dan dapat menjalankan aktivitas berbahaya |
| H2 | Ransomware | Mengunci akses atau mengenkripsi file dan dapat meminta tebusan |
| H3 | Spyware | Memantau aktivitas atau mengumpulkan informasi |
| H4 | Adware | Menampilkan iklan tidak diinginkan dan dapat mengarahkan browser |
| H5 | Worm | Program mandiri yang dapat menggandakan diri dan menyebar antarperangkat |

### 3.4 Daftar Evidence
| Kode | Gejala |
|---|---|
| E1 | Perangkat melambat atau sering crash |
| E2 | Iklan/pop-up muncul tanpa diminta |
| E3 | Homepage berubah atau browser melakukan redirect |
| E4 | Program/proses tak dikenal muncul setelah menjalankan file dari sumber tak tepercaya |
| E5 | File tak dapat dibuka/terenkripsi dan muncul pesan tebusan |
| E6 | Aktivitas kamera/mikrofon atau tindakan perangkat tak dikenal |
| E7 | Aktivitas jaringan meningkat tanpa alasan yang jelas |
| E8 | Antivirus/fitur keamanan tiba-tiba nonaktif atau tak dapat dijalankan |
| E9 | Aktivitas login atau perubahan kata sandi akun tidak dikenali |
| E10 | Program/file mencurigakan terlihat menyebar di beberapa perangkat jaringan |

Daftar dan nilai likelihood lengkap dapat dilihat pada halaman Basis Pengetahuan aplikasi dan file `data/knowledge_base.json`.

### 3.5 Alur Sistem
1. Pengguna membuka MalwareGuard.
2. Sistem menampilkan informasi fungsi dan batasan.
3. Pengguna membuka halaman Diagnosis.
4. Pengguna memilih satu atau lebih gejala.
5. Sistem memeriksa apakah minimal satu gejala dipilih.
6. Sistem mengambil prior dan likelihood dari basis pengetahuan.
7. Mesin inferensi menghitung skor masing-masing hipotesis.
8. Skor dinormalisasi menjadi posterior dan diurutkan.
9. Sistem menampilkan peringkat dugaan, gejala terpilih, serta rekomendasi.
10. Pengguna dapat mengulang diagnosis.

Flowchart tersedia di `docs/flowchart.md`.

### 3.6 Perancangan Basis Pengetahuan
Prior awal untuk lima hipotesis ditetapkan seragam sebesar 0,20. Nilai likelihood merupakan asumsi ilustratif rancangan yang mempertimbangkan kecocokan deskripsi gejala dengan karakteristik umum malware pada referensi publik. Nilai ini bukan angka statistik yang diukur dari dataset dan belum mendapat validasi pakar. Oleh karena itu, nilai tersebut perlu ditinjau dosen/pakar atau dikalibrasi dengan dataset berlabel sebelum digunakan untuk klaim empiris.

---

## BAB IV. IMPLEMENTASI

### 4.1 Perangkat dan Teknologi
- Bahasa pemrograman: Python.
- Framework antarmuka: Streamlit.
- Format basis pengetahuan: JSON.
- Mesin inferensi: modul Python `core/bayes.py`.
- Pengujian logika: Python unittest.

### 4.2 Struktur Program
- `app.py`: halaman dan interaksi aplikasi.
- `core/bayes.py`: validasi input, penghitungan skor, dan normalisasi posterior.
- `data/knowledge_base.json`: hipotesis, gejala, prior, dan likelihood.
- `tests/test_bayes.py`: pengujian unit mesin inferensi.

### 4.3 Fitur Aplikasi
1. Beranda dan disclaimer.
2. Diagnosis berbasis checklist gejala.
3. Hasil diagnosis berupa peringkat hipotesis dan posterior.
4. Evidence yang dipilih.
5. Rekomendasi tindak lanjut defensif.
6. Penjelasan metode Bayes.
7. Tampilan basis pengetahuan dan nilai probabilitas.
8. Halaman Tentang dan referensi.

### 4.4 Cara Menjalankan
1. Siapkan Python dan unduh repository.
2. Pasang dependensi dari `requirements.txt`.
3. Jalankan perintah `streamlit run app.py`.
4. Buka alamat lokal yang ditampilkan Streamlit.

### 4.5 Dokumentasi Tampilan
[Masukkan screenshot asli dari aplikasi yang dijalankan: Beranda, halaman Diagnosis sebelum input, hasil diagnosis, Metode Bayes, dan Basis Pengetahuan. Jangan menggunakan gambar mockup sebagai bukti aplikasi berjalan.]

---

## BAB V. PENGUJIAN DAN PEMBAHASAN

### 5.1 Pengujian Unit
Sembilan unit test mesin inferensi telah dilaporkan lulus pada pengujian lokal. Cakupan meliputi empat skenario hipotesis utama, normalisasi posterior, input kosong, ID gejala tidak dikenal, gejala duplikat, dan jumlah prior tidak valid. Bukti output terminal perlu dilampirkan bila tersedia.

### 5.2 Contoh Perhitungan Manual
Contoh lengkap untuk E5 tersedia di `docs/bayes-worked-example.md`. Untuk E5, prior setiap hipotesis 0,20 dan likelihood masing-masing adalah Trojan 0,01; Ransomware 0,98; Spyware 0,01; Adware 0,01; Worm 0,01. Skor Ransomware adalah 0,20 × 0,98 = 0,196. Jumlah seluruh skor adalah 0,204, sehingga posterior Ransomware = 0,196 / 0,204 = 96,08%.

### 5.3 Hasil Skenario Prototipe
| Evidence | Dugaan tertinggi | Posterior |
|---|---|---:|
| E5 | Ransomware | 96,08% |
| E2 + E3 | Adware | 86,44% |
| E6 | Spyware | 65,38% |
| E10 | Worm | 62,07% |

Angka tersebut adalah hasil perhitungan dari basis pengetahuan prototipe, bukan probabilitas empiris infeksi dan bukan akurasi model.

### 5.4 Pengujian Fungsional
Pengguna telah mengonfirmasi aplikasi dapat dijalankan secara lokal. Pemeriksaan seluruh interaksi antarmuka dan skenario masih harus dicatat menggunakan `docs/testing-checklist.md`. Kolom hasil aktual dan bukti screenshot harus diisi berdasarkan pengujian nyata; jangan mengisi hasil yang belum dilakukan.

### 5.5 Pembahasan Keterbatasan
Hasil dipengaruhi oleh kualitas nilai prior dan likelihood. Karena nilai saat ini masih asumsi ilustratif, hasil hanya memperlihatkan cara kerja inferensi. Selain itu, asumsi independensi bersyarat dapat menyederhanakan hubungan antargejala. Aplikasi tidak melakukan pemindaian perangkat dan tidak dapat membuktikan infeksi. Evaluasi akurasi memerlukan data uji berlabel dan prosedur evaluasi yang terpisah.

---

## BAB VI. KESIMPULAN DAN SARAN

### 6.1 Kesimpulan Sementara
MalwareGuard telah dibangun sebagai prototipe Sistem Berbasis Pengetahuan untuk diagnosis awal ancaman malware menggunakan Teorema Bayes. Aplikasi menerima gejala yang dipilih manual, menghitung posterior untuk lima hipotesis, mengurutkan hasil, dan menampilkan rekomendasi. Mesin inferensi memiliki unit test awal dan aplikasi telah berhasil dijalankan secara lokal oleh pengguna.

Hasil tidak boleh ditafsirkan sebagai kepastian infeksi atau akurasi deteksi karena prior dan likelihood masih berupa asumsi ilustratif, belum divalidasi pakar atau dataset. Pengujian antarmuka menyeluruh dan penyesuaian laporan terhadap template resmi masih diperlukan.

### 6.2 Saran
1. Meminta dosen/pakar meninjau hipotesis, gejala, prior, dan likelihood.
2. Menggunakan dataset berlabel jika penelitian ingin mengukur performa prediksi.
3. Melaksanakan uji fungsional dan usability secara terstruktur.
4. Memperluas basis pengetahuan dengan sumber dan alasan pemberian nilai yang dapat ditelusuri.

---

## DAFTAR PUSTAKA AWAL
1. Australian Cyber Security Centre. (n.d.). *Learn about malware*. https://www.cyber.gov.au/learn-about-malware
2. Canadian Centre for Cyber Security. (n.d.). *Protect your organization from malware (ITSAP.00.057)*. https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057
3. Australian Cyber Security Centre. (2026, September 8). *Detect and remove malware*. https://www.cyber.gov.au/guidance/detect-and-remove-malware
4. MITRE. (n.d.). *MITRE ATT&CK*. https://attack.mitre.org/techniques/

---

## DATA YANG WAJIB DILENGKAPI SEBELUM FINAL
- [ ] Template laporan resmi dari dosen dan penyesuaian format.
- [ ] Nama kelompok dan kelas.
- [ ] Nama seluruh anggota dan kontribusi nyata masing-masing.
- [ ] Screenshot aplikasi asli dari hasil pengujian.
- [ ] Hasil pengujian fungsional aktual dan bukti terminal unit test.
- [ ] Validasi atau persetujuan dosen/pakar atas basis pengetahuan, bila tersedia.
- [ ] Pemeriksaan akhir ejaan, daftar pustaka, dan konsistensi isi dengan aplikasi.
