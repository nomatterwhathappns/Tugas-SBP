# Rancangan Sistem MalwareGuard

## 1. Identitas
- Judul: Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes
- Nama aplikasi: MalwareGuard
- Kategori bidang permasalahan: Diagnosis
- Metode inferensi: Teorema Bayes
- Platform: Python + Streamlit

## 2. Tujuan
Membantu pengguna melakukan diagnosis awal berdasarkan gejala yang diamati, menampilkan peringkat dugaan jenis malware, nilai probabilitas, gejala pendukung, dan saran tindak lanjut.

## 3. Batasan
1. Input gejala dipilih manual oleh pengguna.
2. Aplikasi tidak memindai file, proses, registry, jaringan, atau perangkat.
3. Hasil bukan bukti atau konfirmasi infeksi.
4. Versi awal memakai lima hipotesis: Trojan, Ransomware, Spyware, Adware, dan Worm.
5. Keylogger tidak dibuat sebagai kelas terpisah karena dapat menjadi kemampuan spyware atau malware lain.

## 4. Aktor dan alur
Aktor: pengguna.
1. Membuka aplikasi dan membaca batasan diagnosis.
2. Memilih satu atau lebih gejala yang diamati.
3. Mengirim pilihan gejala.
4. Sistem mengambil prior dan likelihood dari basis pengetahuan.
5. Mesin inferensi menghitung posterior setiap hipotesis.
6. Sistem mengurutkan hasil dari probabilitas tertinggi.
7. Sistem menampilkan hasil, gejala terpilih, penjelasan ringkas, dan rekomendasi.
8. Jika tidak ada gejala dipilih, sistem meminta pengguna memilih minimal satu gejala.

## 5. Hipotesis malware
| Kode | Jenis | Karakteristik umum |
|---|---|---|
| H1 | Trojan | Menyamar sebagai program sah untuk menjalankan aktivitas berbahaya |
| H2 | Ransomware | Mengunci akses atau mengenkripsi file dan meminta tebusan |
| H3 | Spyware | Memantau aktivitas atau mengumpulkan informasi secara diam-diam |
| H4 | Adware | Menampilkan iklan yang tidak diinginkan; dapat mengarahkan browser |
| H5 | Worm | Program mandiri yang menggandakan diri dan menyebar antarperangkat |

## 6. Evidence/gejala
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

Gejala di atas adalah indikator potensial, bukan indikator yang secara tunggal membuktikan infeksi. Performa lambat dan aktivitas jaringan tinggi, misalnya, memiliki banyak kemungkinan penyebab.

## 7. Metode inferensi
Untuk satu evidence:

P(H_i | E) = [P(E | H_i) × P(H_i)] / P(E)

Untuk beberapa evidence dengan asumsi independensi bersyarat (Naive Bayes):

Score(H_i) = P(H_i) × Π P(E_j | H_i)

Posterior ternormalisasi:

P(H_i | E_1,...,E_n) = Score(H_i) / Σ Score(H_k)

Implementasi menggunakan log-probability agar perkalian banyak likelihood tidak mengalami underflow numerik. Evidence yang tidak dipilih tidak dimasukkan sebagai evidence negatif pada versi awal.

## 8. Dasar nilai probabilitas
- Prior awal dibuat sama (0,20 per hipotesis) sebagai baseline prototipe, bukan klaim prevalensi malware.
- Likelihood awal dalam data/knowledge_base.json merupakan asumsi ilustratif rancangan untuk demonstrasi akademik; belum divalidasi oleh pakar/domain expert.
- Nilai likelihood disusun berdasarkan kecocokan gejala dengan deskripsi perilaku malware dalam referensi publik, tetapi bukan frekuensi empiris yang diukur dari dataset.
- Nilai perlu ditinjau dosen/pakar atau dikalibrasi dengan dataset berlabel sebelum klaim akurasi dibuat.
- Asumsi independensi antar-gejala adalah penyederhanaan; gejala nyata dapat saling berkorelasi.

## 9. Rekomendasi aman
- Jalankan pemindaian penuh dengan antivirus tepercaya yang diperbarui.
- Perbarui OS dan aplikasi dari sumber resmi.
- Hindari membuka file/tautan/installer yang mencurigakan.
- Jika ada dugaan ransomware atau penyebaran aktif, putuskan koneksi jaringan perangkat jika aman, jangan terburu-buru membayar tebusan, dan minta bantuan administrator/teknisi.
- Jika akun mungkin diambil alih, gunakan perangkat lain yang bersih untuk mengganti kata sandi dan aktifkan MFA.

## 10. Rancangan halaman
1. Beranda dan disclaimer.
2. Diagnosis: checklist gejala.
3. Hasil: urutan hipotesis, probabilitas, evidence, penjelasan dan saran.
4. Tentang metode: prior, likelihood, posterior, asumsi.
5. Basis pengetahuan: daftar hipotesis, gejala, dan likelihood agar transparan.

## 11. Skenario uji awal
- Tidak memilih gejala: validasi input, jangan menghitung.
- E5: Ransomware diharapkan mendapat skor tertinggi.
- E2 + E3: Adware diharapkan mendapat skor tinggi.
- E6: Spyware diharapkan mendapat skor tinggi.
- E10: Worm diharapkan mendapat skor tertinggi.
- Bandingkan setiap output dengan perhitungan manual pada Tahap 4.

## 12. Referensi
1. Canadian Centre for Cyber Security, Protect your organization from malware: https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057
2. Australian Cyber Security Centre, Learn about malware: https://www.cyber.gov.au/learn-about-malware
3. Australian Cyber Security Centre, Detect and remove malware: https://www.cyber.gov.au/guidance/detect-and-remove-malware
4. MITRE ATT&CK: https://attack.mitre.org/techniques/
