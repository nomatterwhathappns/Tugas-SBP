# MalwareGuard

**Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes**

MalwareGuard adalah proyek Sistem Berbasis Pengetahuan (SBP) untuk membantu pengguna melakukan diagnosis awal terhadap kemungkinan ancaman malware berdasarkan gejala yang mereka amati.

> **Batasan:** MalwareGuard bukan antivirus dan tidak memindai file atau perangkat. Hasilnya adalah estimasi dugaan berdasarkan gejala dan basis pengetahuan yang digunakan, bukan konfirmasi infeksi.

## Kategori bidang permasalahan
Diagnosis.

## Rencana teknologi
- Python
- Streamlit
- Mesin inferensi Teorema Bayes
- Basis pengetahuan JSON

## Status pengerjaan
- [x] Tahap 1 — Rancangan sistem dan rancangan awal basis pengetahuan
- [ ] Tahap 2 — Implementasi dan pengujian mesin inferensi Bayes
- [ ] Tahap 3 — Antarmuka aplikasi Streamlit
- [ ] Tahap 4 — Pengujian skenario dan verifikasi perhitungan
- [ ] Tahap 5 — Flowchart, poster, dan laporan
- [ ] Tahap 6 — Persiapan video presentasi

## Menjalankan aplikasi
Instruksi instalasi dan menjalankan aplikasi akan ditambahkan setelah implementasi.

## Catatan metodologi
Nilai prior dan likelihood pada basis pengetahuan awal merupakan **nilai asumsi/penilaian pakar untuk prototipe akademik**, bukan angka prevalensi malware yang diklaim berasal dari statistik publik. Nilai tersebut harus ditinjau dan divalidasi sebelum hasil dipakai sebagai kesimpulan faktual. Perhitungan multi-gejala menggunakan asumsi independensi bersyarat (pendekatan Naive Bayes).

## Referensi awal
- CISA — Malware Tip Card: https://www.cisa.gov/sites/default/files/publications/Malware_1.pdf
- Australian Cyber Security Centre — Learn about malware: https://www.cyber.gov.au/learn-about-malware
- Microsoft Support — Signs that your device might have malware: https://support.microsoft.com/en-gb/defender/how-to-start-a-scan-for-viruses-or-malware-in-microsoft-defender
- Canadian Centre for Cyber Security — Protect your organization from malware: https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057
- NSA — Compromised Personal Network Indicators and Mitigations: https://media.defense.gov/2020/Sep/17/2002499615/-1/-1/0/COMPROMISED_PERSONAL_NETWORK_INDICATORS_AND_MITIGATIONS_20200914_FINAL.PDF.pdf
- MITRE ATT&CK — Techniques: https://attack.mitre.org/techniques/
