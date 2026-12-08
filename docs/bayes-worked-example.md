# Contoh Perhitungan Manual Teorema Bayes

Dokumen ini memberi contoh yang dapat dicocokkan dengan halaman hasil MalwareGuard. Nilai prior dan likelihood di bawah adalah nilai prototipe saat ini, bukan statistik empiris.

## Skenario: gejala E5
Evidence E5: file tidak dapat dibuka/terenkripsi dan muncul pesan tebusan.

### 1. Prior
Lima hipotesis menggunakan prior seragam:
- P(Trojan) = 0,20
- P(Ransomware) = 0,20
- P(Spyware) = 0,20
- P(Adware) = 0,20
- P(Worm) = 0,20

Jumlah prior = 1,00.

### 2. Likelihood E5
Diambil dari `data/knowledge_base.json`:
- P(E5|Trojan) = 0,01
- P(E5|Ransomware) = 0,98
- P(E5|Spyware) = 0,01
- P(E5|Adware) = 0,01
- P(E5|Worm) = 0,01

### 3. Hitung skor tiap hipotesis
Untuk satu evidence, skor = prior × likelihood.

| Hipotesis | Prior | Likelihood E5 | Skor |
|---|---:|---:|---:|
| Trojan | 0,20 | 0,01 | 0,002 |
| Ransomware | 0,20 | 0,98 | 0,196 |
| Spyware | 0,20 | 0,01 | 0,002 |
| Adware | 0,20 | 0,01 | 0,002 |
| Worm | 0,20 | 0,01 | 0,002 |
| **Jumlah** | | | **0,204** |

### 4. Normalisasi posterior
P(Ransomware|E5) = 0,196 / 0,204 = 0,960784...

Dalam persentase:
**P(Ransomware|E5) = 96,08%**

Untuk hipotesis lain:
- P(Trojan|E5) = 0,002 / 0,204 = 0,98%
- P(Spyware|E5) = 0,002 / 0,204 = 0,98%
- P(Adware|E5) = 0,002 / 0,204 = 0,98%
- P(Worm|E5) = 0,002 / 0,204 = 0,98%

Jumlah posterior ≈ 100% (perbedaan kecil dapat muncul karena pembulatan).

## 5. Interpretasi
Dalam basis pengetahuan prototipe ini, E5 membuat hipotesis Ransomware memperoleh posterior relatif tertinggi. Angka 96,08% **tidak berarti** perangkat pengguna memiliki peluang nyata 96,08% terinfeksi ransomware. Angka tersebut hanya menunjukkan pembagian bobot posterior di antara lima hipotesis yang tersedia, berdasarkan prior dan likelihood asumsi prototipe.

## 6. Asumsi dan batasan
- Prior 0,20 dipilih sebagai baseline seragam, bukan angka prevalensi.
- Likelihood E5 0,98 dan 0,01 adalah asumsi ilustratif, bukan hasil pengukuran dataset.
- Model hanya membandingkan lima hipotesis yang tersedia.
- Diagnosis menggunakan input gejala manual, bukan hasil pemindaian perangkat.
- Validasi pakar/dosen atau kalibrasi dataset masih diperlukan.

## 7. Contoh tambahan E2 + E3
Untuk dua gejala, pendekatan Naive Bayes menggunakan:
Score(H) = Prior(H) × P(E2|H) × P(E3|H)

| Hipotesis | Perhitungan skor | Skor |
|---|---|---:|
| Trojan | 0,20 × 0,15 × 0,25 | 0,0075 |
| Ransomware | 0,20 × 0,05 × 0,05 | 0,0005 |
| Spyware | 0,20 × 0,20 × 0,25 | 0,0100 |
| Adware | 0,20 × 0,85 × 0,75 | 0,1275 |
| Worm | 0,20 × 0,10 × 0,10 | 0,0020 |
| **Jumlah skor** | | **0,1475** |

Posterior Adware = 0,1275 / 0,1475 = **86,44%** (pembulatan dua desimal).
