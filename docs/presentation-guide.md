# Panduan Video Presentasi MalwareGuard

> Panduan ini disusun agar video mengikuti ketentuan tugas. Durasi sasaran 8–10 menit. Isi bagian identitas sesuai kondisi kelompok yang sebenarnya. Jangan mengarang nama anggota atau kontribusi.

## Checklist sebelum merekam
- [ ] Poster JPEG siap dan ditampilkan di awal video.
- [ ] Flowchart sesuai alur aplikasi versi terakhir.
- [ ] Aplikasi dapat dijalankan dari awal sampai hasil diagnosis.
- [ ] Nama kelompok, kelas, nama/foto anggota, dan peran tersedia.
- [ ] Logo Universitas Indraprasta PGRI disiapkan sesuai ketentuan.
- [ ] Perwakilan presenter siap tampil.
- [ ] Contoh perhitungan E5 sudah dipahami.
- [ ] Rekaman layar dan suara diuji.
- [ ] Pastikan tidak ada data pribadi terlihat.

## Alur video (target 8–10 menit)

| Waktu | Segmen | Isi |
|---|---|---|
| 00:00–00:40 | Poster dan identitas | Tampilkan poster JPEG, nama kelompok, kelas, mata kuliah |
| 00:40–01:20 | Anggota kelompok | Tampilkan nama/foto anggota dan kontribusi nyata |
| 01:20–02:10 | Latar belakang | Masalah gejala malware dan alasan membuat sistem diagnosis awal |
| 02:10–03:00 | Tujuan dan batasan | Kategori Diagnosis; input manual; bukan antivirus/pemindai perangkat |
| 03:00–04:00 | Basis pengetahuan | Lima hipotesis dan contoh gejala; jelaskan sumber deskripsi |
| 04:00–05:40 | Metode Bayes | Rumus dasar, prior, likelihood, posterior, asumsi Naive Bayes |
| 05:40–06:20 | Flowchart | Jelaskan alur dari input gejala sampai hasil |
| 06:20–08:50 | Demo aplikasi | Beranda, diagnosis E5, hasil, metode, basis pengetahuan |
| 08:50–09:30 | Kesimpulan | Kegunaan prototipe, keterbatasan, pengembangan |
| 09:30–10:00 | Penutup | Ucapan terima kasih |

## Naskah inti yang dapat disesuaikan

### Pembukaan
“Assalamu’alaikum warahmatullahi wabarakatuh. Kami dari kelompok [nama kelompok], kelas [kelas], akan mempresentasikan proyek Sistem Berbasis Pengetahuan berjudul ‘Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes’, dengan nama aplikasi MalwareGuard.”

### Permasalahan dan tujuan
“Pengguna perangkat dapat menemukan gejala seperti pop-up yang tidak diinginkan, browser redirect, aktivitas akun yang tidak dikenal, atau file yang tidak dapat diakses. Gejala tersebut belum tentu membuktikan adanya malware. Karena itu, MalwareGuard dibuat untuk membantu mengelompokkan dugaan awal berdasarkan gejala yang dipilih pengguna.”

### Kategori dan batasan
“Bidang permasalahan proyek ini adalah Diagnosis. Pengguna memilih gejala secara manual. Aplikasi tidak memindai perangkat dan bukan pengganti antivirus. Hasil yang diberikan merupakan estimasi berdasarkan basis pengetahuan prototipe.”

### Metode
“Teorema Bayes digunakan untuk memperbarui probabilitas hipotesis setelah evidence diketahui. Prior merupakan probabilitas awal, likelihood merupakan peluang evidence pada hipotesis tertentu, dan posterior merupakan hasil setelah evidence dipertimbangkan. Untuk beberapa gejala, aplikasi menggunakan pendekatan Naive Bayes dengan asumsi independensi bersyarat.”

### Demo
“Pada contoh ini kami memilih gejala E5, yaitu file tidak dapat dibuka atau terenkripsi dan muncul pesan tebusan. Aplikasi menghitung skor setiap hipotesis, menormalisasikannya, lalu menampilkan urutan dugaan. Pada basis pengetahuan prototipe saat ini, Ransomware menjadi hipotesis dengan posterior tertinggi. Nilai ini bukan konfirmasi bahwa perangkat benar-benar terinfeksi.”

### Keterbatasan
“Nilai prior dan likelihood yang digunakan masih berupa asumsi ilustratif dan belum divalidasi pakar atau dataset berlabel. Oleh sebab itu, persentase yang tampil tidak dapat disebut akurasi deteksi. Pengembangan selanjutnya adalah validasi basis pengetahuan dan pengujian menggunakan data berlabel.”

### Penutup
“Demikian presentasi proyek MalwareGuard. Kami berharap prototipe ini dapat menjadi media pembelajaran penerapan Teorema Bayes pada sistem diagnosis awal. Terima kasih.”

## Pengaturan publikasi YouTube sesuai panduan
- Judul: `[NAMAKELOMPOK_KELAS_UNINDRA] (MalwareGuard)`
- Visibilitas: Public.
- Audience: Not made for kids.
- Deskripsi memuat identitas tugas, metode inferensi, judul proyek, nama kelompok, serta seluruh anggota.
- Masukkan tautan video dan laporan ke formulir pengumpulan sesuai instruksi dosen.

## Catatan
Pastikan poster ditampilkan pada awal video. Gunakan durasi maksimal yang dianjurkan dosen (maksimal 10 menit). Nama anggota, foto, pembagian tugas, dan klaim pengujian harus sesuai fakta.
