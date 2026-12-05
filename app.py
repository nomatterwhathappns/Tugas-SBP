import json
from pathlib import Path

import streamlit as st

from core.bayes import diagnose, KnowledgeBaseError

ROOT = Path(__file__).resolve().parent
with (ROOT / "data" / "knowledge_base.json").open(encoding="utf-8") as file:
    KB = json.load(file)

st.set_page_config(page_title="MalwareGuard", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif}
.hero {padding:1.6rem;border-radius:18px;background:linear-gradient(120deg,#101c32,#203c56 60%,#315d68);color:#fff;margin-bottom:1rem}
.hero p {color:#d4e0e8;margin:0}
.result {border:1px solid rgba(128,145,160,.3);border-radius:12px;padding:1rem;margin:.5rem 0}
</style>
""", unsafe_allow_html=True)

def header():
    st.markdown('<div class="hero"><small>KNOWLEDGE-BASED SYSTEM · BAYES INFERENCE</small><h1>🛡️ MalwareGuard</h1><p>Diagnosis awal ancaman malware berdasarkan gejala yang kamu amati.</p></div>', unsafe_allow_html=True)

def disclaimer():
    st.info("MalwareGuard bukan antivirus dan tidak memindai perangkat. Hasilnya adalah estimasi berdasarkan gejala dan basis pengetahuan, bukan konfirmasi infeksi.")

def recommendations(malware_id):
    items = {
        "TROJAN": ["Jangan jalankan kembali file atau installer yang mencurigakan.", "Jalankan pemindaian penuh dengan antivirus tepercaya yang diperbarui.", "Tinjau aplikasi yang tidak dikenal."],
        "RANSOMWARE": ["Jika enkripsi aktif dicurigai, putuskan koneksi jaringan bila aman dilakukan.", "Jangan terburu-buru membayar tebusan; minta bantuan teknisi/administrator.", "Periksa cadangan data yang terpisah dari perangkat terdampak."],
        "SPYWARE": ["Tinjau izin aplikasi dan ekstensi browser.", "Jalankan pemindaian penuh dengan perangkat lunak keamanan tepercaya.", "Jika akun diduga diakses pihak lain, ganti kata sandi dari perangkat lain yang bersih dan aktifkan MFA."],
        "ADWARE": ["Periksa ekstensi browser yang tidak dikenal.", "Tinjau aplikasi baru dan pengaturan notifikasi situs.", "Reset pengaturan browser bila redirect tetap terjadi."],
        "WORM": ["Jika penyebaran aktif dicurigai, pisahkan perangkat dari jaringan bila aman.", "Minta administrator memeriksa perangkat lain pada jaringan.", "Perbarui sistem dan jalankan pemindaian keamanan."]
    }
    return items.get(malware_id, ["Jalankan pemeriksaan keamanan menggunakan perangkat lunak tepercaya."])

with st.sidebar:
    st.markdown("## 🛡️ MalwareGuard")
    page = st.radio("Navigasi", ["Beranda", "Diagnosis", "Metode Bayes", "Basis Pengetahuan", "Tentang"])
    st.caption("Prototipe akademik — bukan antivirus.")

if page == "Beranda":
    header()
    disclaimer()
    a,b,c = st.columns(3)
    a.metric("Jenis ancaman", len(KB["malware_types"]))
    b.metric("Gejala terdaftar", len(KB["symptoms"]))
    c.metric("Metode inferensi", "Bayes")
    st.subheader("Kenali indikasi, pahami hasil")
    st.write("Pilih gejala yang benar-benar kamu amati. MalwareGuard mengolahnya menjadi peringkat dugaan berdasarkan prior dan likelihood pada basis pengetahuan.")
    st.markdown("1. Buka menu **Diagnosis**.\n2. Pilih gejala yang diamati.\n3. Tekan **Proses diagnosis**.\n4. Pelajari hasil dan rekomendasi.")
    st.warning("Gejala seperti perangkat lambat atau jaringan sibuk juga dapat disebabkan masalah normal. Jangan mengambil keputusan besar hanya dari hasil aplikasi.")

elif page == "Diagnosis":
    header()
    st.subheader("Diagnosis berdasarkan gejala")
    disclaimer()
    st.write("Pilih hanya gejala yang memang kamu amati.")
    selected = []
    cols = st.columns(2)
    for index, symptom in enumerate(KB["symptoms"]):
        with cols[index % 2]:
            if st.checkbox(f'{symptom["id"]} · {symptom["name"]}', key=f'symptom_{symptom["id"]}'):
                selected.append(symptom["id"])
    st.caption(f"{len(selected)} gejala dipilih")
    if st.button("Proses diagnosis", type="primary", use_container_width=True):
        if not selected:
            st.error("Pilih minimal satu gejala sebelum memproses diagnosis.")
            st.session_state.pop("diagnosis_result", None)
            st.session_state.pop("diagnosis_selected", None)
        else:
            try:
                st.session_state["diagnosis_result"] = diagnose(selected, KB)
                st.session_state["diagnosis_selected"] = selected
            except (ValueError, KnowledgeBaseError) as error:
                st.error(str(error))
    results = st.session_state.get("diagnosis_result")
    if results and selected != st.session_state.get("diagnosis_selected", []):
        st.info("Pilihan gejala berubah. Tekan **Proses diagnosis** lagi untuk memperbarui hasil.")
    elif results:
        st.divider()
        st.subheader("Hasil diagnosis")
        top = results[0]
        x,y = st.columns(2)
        x.metric("Dugaan tertinggi", top["name"])
        y.metric("Nilai posterior", f'{top["percentage"]:.2f}%')
        for rank, item in enumerate(results, 1):
            st.markdown(f'<div class="result"><b>#{rank} · {item["name"]}</b><h3>{item["percentage"]:.2f}%</h3></div>', unsafe_allow_html=True)
            st.progress(float(item["probability"]))
        st.markdown("#### Evidence yang dipilih")
        for symptom in KB["symptoms"]:
            if symptom["id"] in st.session_state.get("diagnosis_selected", []):
                st.markdown(f'- {symptom["id"]} — {symptom["name"]}')
        st.markdown(f'#### Rekomendasi untuk dugaan {top["name"]}')
        for item in recommendations(top["id"]):
            st.markdown(f"- {item}")
        with st.expander("Bagaimana hasil dihitung?"):
            st.write("Skor(H) = Prior(H) × Likelihood(E1|H) × ... × Likelihood(En|H). Skor dinormalisasi agar posterior berjumlah 100%. Pendekatan Naive Bayes mengasumsikan evidence independen bersyarat. Persentase bukan kepastian infeksi.")

elif page == "Metode Bayes":
    header()
    st.subheader("Metode Teorema Bayes")
    st.latex(r"P(H|E)=\frac{P(E|H)\times P(H)}{P(E)}")
    st.write("Untuk beberapa gejala, sistem menggunakan pendekatan Naive Bayes:")
    st.latex(r"Score(H_i)=P(H_i)\prod_{j=1}^{n}P(E_j|H_i)")
    st.latex(r"P(H_i|E_1,\ldots,E_n)=\frac{Score(H_i)}{\sum_k Score(H_k)}")
    st.markdown("- **Hipotesis (H):** jenis malware yang dinilai.\n- **Evidence (E):** gejala yang dipilih.\n- **Prior:** probabilitas awal.\n- **Likelihood:** peluang gejala muncul jika hipotesis benar.\n- **Posterior:** probabilitas setelah evidence dipertimbangkan.")
    st.warning("Gejala nyata dapat saling berkaitan. Prior dan likelihood saat ini adalah asumsi prototipe, bukan hasil pengukuran dataset.")

elif page == "Basis Pengetahuan":
    header()
    st.subheader("Basis pengetahuan")
    st.markdown("#### Jenis malware")
    for item in KB["malware_types"]:
        st.markdown(f'**{item["name"]}** — {item["description"]}')
    st.markdown("#### Prior")
    st.json(KB["priors"])
    st.markdown("#### Likelihood tiap gejala")
    for symptom in KB["symptoms"]:
        with st.expander(f'{symptom["id"]} · {symptom["name"]}'):
            st.json(symptom["likelihoods"])
    st.warning(KB["probability_note"])

else:
    header()
    st.subheader("Tentang MalwareGuard")
    st.write("Proyek Sistem Berbasis Pengetahuan untuk diagnosis awal ancaman malware berdasarkan gejala yang diamati pengguna.")
    st.markdown("**Kategori masalah:** Diagnosis  \n**Metode inferensi:** Teorema Bayes  \n**Platform:** Python + Streamlit")
    st.markdown("#### Referensi")
    for ref in KB.get("references", []):
        st.markdown(f'- [{ref["title"]}]({ref["url"]})')
