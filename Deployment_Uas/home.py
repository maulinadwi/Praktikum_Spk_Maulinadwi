
import streamlit as st

st.set_page_config(
    page_title="MindCare",
    page_icon="🧠",
    layout="wide"
)

# =========================
# CSS TAMPILAN
# =========================
st.markdown("""
<style>
    /* BACKGROUND UTAMA */
    .stApp {
        background-color: #FAFBFD;
        color: #17233F;
    }

    .block-container {
        padding-top: 3rem !important;
        padding-bottom: 2rem;
        max-width: 1250px;
    }

    h1, h2, h3 {
        color: #17233F !important;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: #F2F6FC;
        border-right: 1px solid #E1EAF5;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 2rem;
    }

    [data-testid="stSidebarNav"] {
        padding: 15px 12px;
    }

    [data-testid="stSidebarNavLink"] {
        background-color: #FFFFFF;
        border: 1px solid #E5ECF5;
        border-radius: 12px;
        padding: 12px 15px;
        margin-bottom: 10px;
        transition: 0.2s;
    }

    [data-testid="stSidebarNavLink"] p {
        color: #34445F !important;
        font-size: 15px;
        font-weight: 600;
    }

    [data-testid="stSidebarNavLink"]:hover {
        background-color: #E8F1FF;
        border-color: #BBD5FA;
    }

    [data-testid="stSidebarNavLink"][aria-current="page"] {
        background-color: #DCEAFF;
        border: 1px solid #BBD5FA;
    }

    [data-testid="stSidebarNavLink"][aria-current="page"] p {
        color: #2468C4 !important;
        font-weight: 800;
    }

    /* HEADER MINDCARE */
    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 27px;
        font-weight: 800;
        line-height: 1.5;
        color: #17233F;
        padding-top: 8px;
        padding-bottom: 22px;
        margin-bottom: 5px;
    }

    .brand span {
        color: #4386DF;
    }

    /* HERO */
    .hero {
        background: linear-gradient(110deg, #FFFFFF 45%, #EAF3FF 100%);
        border-radius: 18px;
        padding: 45px 35px;
        border: 1px solid #E2EBF8;
        margin-bottom: 28px;
        min-height: 260px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .hero-title {
        font-size: 42px;
        font-weight: 800;
        line-height: 1.2;
        color: #17233F;
    }

    .hero-title span {
        color: #367DD5;
    }

    .hero-desc {
        font-size: 17px;
        color: #52617C;
        margin-top: 15px;
        line-height: 1.6;
    }

    .brain {
        font-size: 100px;
        text-align: center;
        background: #DDEBFF;
        border-radius: 50%;
        width: 180px;
        height: 180px;
        margin: auto;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    /* SECTION */
    .section-title {
        font-size: 25px;
        font-weight: 750;
        color: #17233F;
        border-left: 5px solid #4386DF;
        padding-left: 12px;
        margin-bottom: 12px;
    }

    .section-desc {
        color: #52617C;
        font-size: 16px;
        line-height: 1.6;
        margin-bottom: 15px;
    }

    /* FEATURE CARDS */
    .feature-card {
        padding: 20px 17px;
        border-radius: 17px;
        min-height: 125px;
        display: flex;
        align-items: center;
        gap: 13px;
        margin-bottom: 12px;
    }

    .feature-icon {
        font-size: 34px;
        min-width: 65px;
        height: 65px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .feature-title {
        font-size: 17px;
        font-weight: 750;
        color: #17233F;
        margin-bottom: 7px;
    }

    .feature-text {
        font-size: 14px;
        color: #52617C;
        line-height: 1.5;
    }

    .blue {
        background: #EDF4FF;
    }

    .blue .feature-icon {
        background: #D6E6FF;
    }

    .green {
        background: #EDF8F2;
    }

    .green .feature-icon {
        background: #D8F0DF;
    }

    .purple {
        background: #F3F0FC;
    }

    .purple .feature-icon {
        background: #E5DCFA;
    }

    .peach {
        background: #FFF4E9;
    }

    .peach .feature-icon {
        background: #FFE5C8;
    }

    /* LANGKAH PENGGUNAAN */
    .step-card {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 17px;
        background: #F0F5FF;
        border-radius: 15px;
        min-height: 100px;
        margin-bottom: 10px;
    }

    .step-number {
        background: #DCEAFF;
        color: #2468C4;
        min-width: 55px;
        height: 55px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        font-weight: 800;
    }

    .step-title {
        font-size: 16px;
        font-weight: 750;
        color: #17233F;
    }

    .step-text {
        font-size: 14px;
        color: #52617C;
        margin-top: 4px;
    }

    /* CALL TO ACTION */
    .cta {
        background: #EAF2FF;
        border: 1px solid #DCE8FA;
        border-radius: 18px;
        padding: 25px;
        margin-top: 18px;
        margin-bottom: 10px;
    }

    .cta-title {
        font-size: 22px;
        font-weight: 800;
        color: #17233F;
    }

    .cta-text {
        color: #52617C;
        font-size: 15px;
        margin-top: 5px;
    }

    .note {
        color: #52617C;
        font-size: 13px;
        text-align: right;
        padding-top: 20px;
    }

    /* TOMBOL */
    div.stButton > button {
        background-color: #4386DF;
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 28px;
        font-weight: 700;
        transition: 0.2s;
    }

    div.stButton > button:hover {
        background-color: #286BC3;
        color: white;
        border: none;
    }

    hr {
        border-color: #E3EAF4;
        margin-top: 25px;
        margin-bottom: 25px;
    }

    /* RESPONSIVE */
    @media (max-width: 768px) {
        .block-container {
            padding-top: 2rem !important;
        }

        .hero-title {
            font-size: 30px;
        }

        .brain {
            font-size: 75px;
            width: 130px;
            height: 130px;
            margin-top: 20px;
        }

        .feature-card {
            min-height: 100px;
        }
    }
</style>
""", unsafe_allow_html=True)


# =========================
# HEADER
# =========================
st.markdown("""
<div class="brand">
    🧠 <div>Mind<span>Care</span></div>
</div>
""", unsafe_allow_html=True)


# =========================
# HERO
# =========================
col1, col2 = st.columns([2.2, 1])

with col1:
    st.markdown("""
    <div class="hero">
        <div class="hero-title">
            Memahami<br>
            Kesehatan Mental <span>Remaja</span>
        </div>
        <div class="hero-desc">
            Kenali berbagai faktor yang berkaitan dengan kesehatan
            mental remaja melalui pengolahan dan klasifikasi data.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="hero"
         style="display:flex; align-items:center; justify-content:center;">
        <div class="brain">🧠</div>
    </div>
    """, unsafe_allow_html=True)


# =========================
# TENTANG APLIKASI
# =========================
st.markdown("""
<div class="section-title">Tentang Aplikasi</div>
<div class="section-desc">
    MindCare merupakan aplikasi yang dibuat untuk membantu
    mengolah dan mengklasifikasikan data remaja berdasarkan
    faktor digital, gaya hidup, dan psikologis.
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

fitur = [
    ("📱", "Kebiasaan Digital",
     "Penggunaan media sosial dan aktivitas digital.", "blue"),
    ("🌿", "Pola Hidup",
     "Kebiasaan tidur dan aktivitas fisik.", "green"),
    ("🧩", "Kondisi Psikologis",
     "Stres, kecemasan, dan ketergantungan.", "purple"),
    ("🤝", "Interaksi Sosial",
     "Hubungan dengan lingkungan sekitar.", "peach")
]

for kolom, item in zip([col1, col2, col3, col4], fitur):
    icon, title, desc, warna = item

    with kolom:
        st.markdown(f"""
        <div class="feature-card {warna}">
            <div class="feature-icon">{icon}</div>
            <div>
                <div class="feature-title">{title}</div>
                <div class="feature-text">{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)


st.divider()


# =========================
# CARA MENGGUNAKAN APLIKASI
# =========================
st.markdown("""
<div class="section-title">Cara Menggunakan Aplikasi</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

langkah = [
    ("01", "Masukkan Data",
     "Isi data remaja pada halaman klasifikasi."),
    ("02", "Proses Klasifikasi",
     "Sistem mengolah data yang dimasukkan."),
    ("03", "Lihat Hasil",
     "Lihat hasil klasifikasi dari sistem.")
]

for kolom, item in zip([col1, col2, col3], langkah):
    nomor, judul, deskripsi = item

    with kolom:
        st.markdown(f"""
        <div class="step-card">
            <div class="step-number">{nomor}</div>
            <div>
                <div class="step-title">{judul}</div>
                <div class="step-text">{deskripsi}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# =========================
# MULAI KLASIFIKASI
# =========================
st.markdown("""
<div class="cta">
    <div class="cta-title">Mulai Klasifikasi</div>
    <div class="cta-text">
        Tekan tombol berikut untuk mulai menggunakan aplikasi.
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 2])

with col1:
    if st.button("Masukkan Data →", use_container_width=True):
        st.switch_page("pages/1_dashboard.py")

with col2:
    st.markdown("""
    <div class="note">
        ⓘ Catatan: Hasil klasifikasi bukan merupakan diagnosis medis.
    </div>
    """, unsafe_allow_html=True)
