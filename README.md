# MalwareGuard

**Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes**

MalwareGuard adalah prototipe Sistem Berbasis Pengetahuan untuk diagnosis awal berdasarkan gejala yang diamati pengguna. Aplikasi bukan antivirus dan tidak memindai perangkat; hasilnya merupakan estimasi berdasarkan basis pengetahuan, bukan konfirmasi infeksi.

- Kategori masalah: **Diagnosis**
- Metode inferensi: **Teorema Bayes** dengan pendekatan Naive Bayes untuk beberapa evidence
- Teknologi: **Python + Streamlit**

## Tahapan
- [x] Tahap 1 — Rancangan sistem dan basis pengetahuan awal
- [x] Tahap 2 — Implementasi mesin inferensi Bayes dan penyusunan unit test
- [x] Tahap 3 — Antarmuka Streamlit
- [ ] Tahap 4 — Pengujian skenario dan verifikasi manual (masih perlu pengujian interaksi dan perhitungan manual)
- [~] Tahap 5 — Flowchart dan poster tersedia; laporan masih berupa draft
- [ ] Tahap 6 — Video presentasi

## Catatan metodologi
Nilai prior dan likelihood pada basis pengetahuan awal adalah asumsi ilustratif rancangan untuk prototipe akademik, belum divalidasi oleh pakar, bukan statistik prevalensi malware atau hasil pengukuran dataset. Nilai perlu ditinjau/dikonsultasikan kepada dosen atau pakar dan divalidasi sebelum hasil ditafsirkan sebagai akurasi empiris. Perhitungan multi-gejala memakai asumsi independensi bersyarat (Naive Bayes).

## Verifikasi awal mesin inferensi
- 9 unit test mesin Bayes lulus pada pengujian lokal.
- Skenario E5, E2+E3, E6, E10 menghasilkan hipotesis tertinggi sesuai rancangan.
- Pengguna telah berhasil menjalankan aplikasi Streamlit secara lokal; pengujian seluruh interaksi dan skenario masih perlu dilanjutkan.

## Struktur awal
- `app.py` — antarmuka aplikasi Streamlit
- `core/bayes.py` — mesin inferensi
- `data/knowledge_base.json` — basis pengetahuan
- `docs/system-design.md` — rancangan sistem
- `tests/test_bayes.py` — unit test mesin inferensi

## Referensi awal
- Canadian Centre for Cyber Security: https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057
- Australian Cyber Security Centre: https://www.cyber.gov.au/learn-about-malware
- Australian Cyber Security Centre, Detect and remove malware: https://www.cyber.gov.au/guidance/detect-and-remove-malware
- MITRE ATT&CK: https://attack.mitre.org/techniques/
