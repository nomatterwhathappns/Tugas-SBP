# MalwareGuard

**Sistem Pakar Diagnosis Ancaman Malware pada Perangkat Menggunakan Metode Teorema Bayes**

MalwareGuard adalah prototipe Sistem Berbasis Pengetahuan untuk membantu diagnosis awal ancaman malware berdasarkan gejala yang diamati dan dipilih manual oleh pengguna.

> **Batasan penting:** MalwareGuard bukan antivirus, tidak memindai file/proses/perangkat, dan tidak memastikan infeksi. Nilai posterior merupakan peringkat relatif dari hipotesis dalam basis pengetahuan prototipe, bukan probabilitas empiris perangkat terinfeksi atau ukuran akurasi.

## Identitas proyek
- Kategori permasalahan: **Diagnosis**
- Metode inferensi: **Teorema Bayes**, dengan pendekatan Naive Bayes untuk beberapa evidence
- Platform: **Python + Streamlit**
- Basis pengetahuan: **JSON**
- Hipotesis: Trojan, Ransomware, Spyware, Adware, Worm
- Evidence: 10 gejala (E1–E10)

## Menjalankan aplikasi
Disarankan menggunakan Python 3.10 atau lebih baru.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Buka alamat lokal yang ditampilkan Streamlit (umumnya http://localhost:8501).

## Menjalankan unit test
```bash
python -m unittest discover -s tests -v
```

## Navigasi aplikasi
1. **Beranda** — penjelasan fungsi dan batasan.
2. **Diagnosis** — checklist gejala dan hasil posterior.
3. **Metode Bayes** — rumus dan asumsi inferensi.
4. **Basis Pengetahuan** — hipotesis, prior, dan likelihood.
5. **Tentang** — identitas proyek dan referensi.

## Struktur repository
- `app.py` — antarmuka Streamlit.
- `core/bayes.py` — mesin inferensi, validasi probabilitas, dan normalisasi posterior.
- `data/knowledge_base.json` — hipotesis, gejala, prior, likelihood, dan referensi.
- `tests/test_bayes.py` — unit test mesin inferensi.
- `docs/system-design.md` — rancangan sistem.
- `docs/flowchart.md` — flowchart alur diagnosis.
- `docs/test-results.md` — hasil pengujian yang telah dilakukan dan batasannya.
- `docs/testing-checklist.md` — prosedur uji fungsional manual.
- `docs/bayes-worked-example.md` — contoh perhitungan manual.
- `docs/report-draft.md` — draft isi laporan, menunggu template resmi.
- `docs/presentation-guide.md` — susunan dan naskah panduan video.

## Tahapan proyek
- [x] Tahap 1 — rancangan sistem dan basis pengetahuan awal.
- [x] Tahap 2 — implementasi mesin inferensi dan unit test.
- [x] Tahap 3 — antarmuka Streamlit dan uji jalan lokal oleh pengguna.
- [ ] Tahap 4 — pengujian fungsional menyeluruh dan pencocokan perhitungan manual.
- [~] Tahap 5 — flowchart tersedia; dokumentasi teknis dan draft laporan dilengkapi; poster dibuat terpisah; laporan akhir menunggu template resmi, identitas kelompok, serta bukti screenshot.
- [ ] Tahap 6 — rekaman dan publikasi video presentasi.

## Catatan metodologi dan validitas
Prior awal menggunakan distribusi seragam 0,20 untuk lima hipotesis. Nilai likelihood pada file JSON adalah asumsi ilustratif untuk demonstrasi prototipe yang disusun dengan mempertimbangkan karakteristik umum malware pada sumber referensi. Nilai tersebut **belum** berasal dari survei pakar, dataset berlabel, atau pengukuran frekuensi empiris. Jangan menyebut output sebagai akurasi, tingkat deteksi, atau peluang nyata infeksi.

Untuk beberapa gejala, mesin mengalikan likelihood dengan asumsi independensi bersyarat (Naive Bayes). Gejala di dunia nyata dapat saling berkorelasi; asumsi ini adalah penyederhanaan model. Evidence yang tidak dipilih tidak dianggap sebagai bukti negatif.

## Sumber rujukan utama
- Australian Cyber Security Centre, [Learn about malware](https://www.cyber.gov.au/learn-about-malware) — tipe malware dan tanda umum kompromi.
- Canadian Centre for Cyber Security, [Protect your organization from malware](https://www.cyber.gc.ca/en/guidance/protect-your-organization-malware-itsap00057) — karakteristik, tanda perangkat, dan tindakan defensif.
- Australian Cyber Security Centre, [Detect and remove malware](https://www.cyber.gov.au/guidance/detect-and-remove-malware) — panduan penanganan.
- MITRE, [ATT&CK](https://attack.mitre.org/techniques/) — referensi perilaku dan teknik ancaman.

## Status validasi saat ini
- 9 unit test mesin inferensi dilaporkan lulus pada pengujian lokal sebelumnya.
- Pengguna telah mengonfirmasi aplikasi berhasil dijalankan secara lokal.
- Uji manual setiap skenario antarmuka, uji usability, validasi pakar, dan evaluasi dataset belum selesai.
- Laporan final belum dapat disusun sesuai format dosen sampai template resmi diterima.
