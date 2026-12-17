
import streamlit as st
import numpy as np
import joblib

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Klasifikasi Depresi Remaja",
    page_icon="🧠",
    layout="wide"
)


# ==========================================
# 2. CSS TAMPILAN MINDCARE
# ==========================================
st.markdown("""
<style>
    /* Background utama */
    .stApp {
        background-color: #FAFBFD;
        color: #17233F;
    }

    /* Lebar halaman dan posisi konten */
    .block-container {
        max-width: 1500px !important;
        width: 100% !important;
        padding: 2rem 2.5rem 3rem 2.5rem !important;
        margin-left: 0 !important;
        margin-right: auto !important;
    }

    h1, h2, h3 {
        color: #17233F !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #F0F5FF;
        border-right: 1px solid #DCE8FA;
    }

    /* Header */
    .page-header {
        background: linear-gradient(110deg, #FFFFFF 35%, #EAF3FF 100%);
        border: 1px solid #E2EBF8;
        border-radius: 18px;
        padding: 28px 32px;
        margin-bottom: 28px;
        box-shadow: 0 4px 15px rgba(40, 85, 140, 0.04);
    }

    .brand-title {
        font-size: 29px;
        font-weight: 800;
        color: #17233F;
        margin-bottom: 9px;
    }

    .brand-title span {
        color: #4386DF;
    }

    .header-desc {
        color: #52617C;
        font-size: 15px;
        line-height: 1.7;
        margin: 0;
    }

    .header-icon {
        font-size: 42px;
        margin-bottom: 8px;
    }

    /* Judul input */
    .input-main-title {
        font-size: 25px;
        font-weight: 800;
        color: #17233F;
        margin-bottom: 5px;
    }

    .input-main-desc {
        color: #78849A;
        font-size: 14px;
        margin-bottom: 24px;
    }

    /* Judul setiap bagian */
    .section-heading {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 21px;
        font-weight: 750;
        color: #17233F;
        border-left: 5px solid #4386DF;
        padding-left: 13px;
        margin: 12px 0 8px 0;
    }

    .section-desc {
        color: #78849A;
        font-size: 13px;
        margin: 0 0 18px 18px;
    }

    /* Label input */
    label {
        color: #34435E !important;
        font-weight: 600 !important;
    }

    /* Kotak input */
    div[data-testid="stNumberInput"],
    div[data-testid="stSelectbox"],
    div[data-testid="stTextInput"] {
        background-color: white;
        border-radius: 10px;
    }

    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {
        border-radius: 9px;
    }

    /* Garis pembatas */
    hr {
        border-color: #E3EAF4;
        margin: 28px 0;
    }

    /* Tombol klasifikasi */
    div.stButton > button {
        background: linear-gradient(100deg, #4386DF, #3478CE);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 13px 20px;
        font-size: 15px;
        font-weight: 750;
        transition: 0.2s;
        box-shadow: 0 4px 10px rgba(67, 134, 223, 0.15);
    }

    div.stButton > button:hover {
        background: #286BC3;
        color: white;
        border: none;
        transform: translateY(-1px);
    }

    /* Catatan input */
    .input-note {
        background: #F0F5FF;
        border: 1px solid #DFEAFB;
        border-radius: 11px;
        padding: 13px 16px;
        color: #52617C;
        font-size: 13px;
        line-height: 1.6;
        margin: 12px 0 18px 0;
    }

    /* Kotak hasil */
    .result-header {
        background: linear-gradient(110deg, #FFFFFF, #EAF3FF);
        border: 1px solid #DCE8FA;
        border-radius: 15px;
        padding: 20px 24px;
        margin-top: 12px;
        margin-bottom: 15px;
    }

    .result-title {
        font-size: 23px;
        font-weight: 800;
        color: #17233F;
        margin-bottom: 5px;
    }

    .result-desc {
        color: #68758B;
        font-size: 13px;
        margin: 0;
    }

    .result-note {
        background: #EAF2FF;
        border: 1px solid #DCE8FA;
        border-radius: 12px;
        padding: 15px;
        color: #52617C;
        font-size: 13px;
        line-height: 1.6;
        margin-top: 15px;
    }

    /* Tampilan pilihan psikologis */
    .psychology-note {
        background: #F3F7FD;
        border: 1px solid #E1EAF6;
        border-radius: 10px;
        padding: 10px 12px;
        color: #68758B;
        font-size: 12px;
        line-height: 1.5;
        margin-top: 5px;
        margin-bottom: 12px;
    }

    /* Responsif */
    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        .page-header {
            padding: 21px;
        }

        .brand-title {
            font-size: 23px;
        }

        .section-heading {
            font-size: 19px;
        }
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD MODEL KNN
# ==========================================
model = joblib.load("model_knn.pkl")

X_train = np.array(model["X_train"])
y_train = np.array(model["y_train"])
k = model["k"]
fitur = model["fitur"]


# ==========================================
# 4. FUNGSI KONVERSI DURASI
# ==========================================
def konversi_durasi(waktu):
    """
    Mengubah format jam:menit menjadi jam desimal.
    Contoh: 05:30 menjadi 5.5
    """
    try:
        jam, menit = waktu.strip().split(":")

        jam = int(jam)
        menit = int(menit)

        if jam < 0 or menit < 0 or menit > 59:
            return None

        return jam + (menit / 60)

    except (ValueError, AttributeError):
        return None


# ==========================================
# 5. FUNGSI EUCLIDEAN DISTANCE
# ==========================================
def euclidean_distance(x1, x2):
    return np.sqrt(
        np.sum((np.array(x1) - np.array(x2)) ** 2)
    )


# ==========================================
# 6. FUNGSI KNN NATIVE
# ==========================================
def knn(X_train, y_train, x_test, k):
    jarak_data = []

    for i in range(len(X_train)):
        jarak = euclidean_distance(x_test, X_train[i])
        jarak_data.append((jarak, y_train[i]))

    # Mengurutkan jarak terkecil
    jarak_data.sort(key=lambda x: x[0])

    # Mengambil K tetangga terdekat
    tetangga = jarak_data[:k]

    # Proses voting
    voting = {}

    for jarak, kelas in tetangga:
        voting[kelas] = voting.get(kelas, 0) + 1

    # Menentukan hasil prediksi
    hasil_prediksi = max(voting, key=voting.get)

    return hasil_prediksi


# ==========================================
# 7. HEADER HALAMAN
# ==========================================
st.markdown("""
<div class="page-header">
    <div class="brand-title">🧠 Mind<span>Care</span></div>
    <div class="header-desc">
        <b>Klasifikasi Depresi Remaja</b><br>
        Aplikasi klasifikasi menggunakan algoritma
        K-Nearest Neighbor (KNN) berdasarkan faktor digital,
        gaya hidup, dan psikologis.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 8. JUDUL INPUT DATA
# ==========================================
st.markdown("""
<div class="input-main-title">Input Data Remaja</div>
<div class="input-main-desc">
    Isi data berikut sesuai dengan kondisi remaja
    yang ingin diklasifikasikan.
</div>
""", unsafe_allow_html=True)


# ==========================================
# 9. FAKTOR DIGITAL
# ==========================================
st.markdown("""
<div class="section-heading">📱 Faktor Digital</div>
<div class="section-desc">
    Informasi mengenai penggunaan media sosial dan aktivitas digital.
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    age = st.number_input(
        "Usia (Tahun)",
        min_value=13,
        max_value=19,
        value=17,
        step=1,
        format="%d"
    )

    gender = st.selectbox(
        "Jenis Kelamin",
        ["Perempuan", "Laki-laki"]
    )

    daily_social_media_text = st.text_input(
        "Durasi Media Sosial per Hari (Jam:Menit)",
        value="05:00",
        placeholder="Contoh: 05:30",
        help="Masukkan durasi dalam format jam:menit."
    )

with col2:
    platform_usage = st.selectbox(
        "Platform yang Digunakan",
        ["Keduanya", "Instagram", "TikTok"]
    )

    screen_time_text = st.text_input(
        "Screen Time Sebelum Tidur (Jam:Menit)",
        value="02:00",
        placeholder="Contoh: 01:30",
        help="Masukkan durasi dalam format jam:menit."
    )

st.markdown("""
<div class="input-note">
    <b>ⓘ Petunjuk pengisian durasi</b><br>
    Gunakan format jam:menit. Contohnya, 05:30 berarti
    5 jam 30 menit dan 01:15 berarti 1 jam 15 menit.
</div>
""", unsafe_allow_html=True)


st.divider()


# ==========================================
# 10. FAKTOR GAYA HIDUP
# ==========================================
st.markdown("""
<div class="section-heading">🌿 Faktor Gaya Hidup</div>
<div class="section-desc">
    Informasi mengenai kebiasaan tidur, akademik, dan aktivitas sosial.
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    sleep_text = st.text_input(
        "Durasi Tidur Setiap Hari (Jam:Menit)",
        value="07:00",
        placeholder="Contoh: 07:30",
        help="Masukkan durasi tidur dalam format jam:menit."
    )

    academic_performance = st.number_input(
        "Nilai Akademik",
        min_value=2.04,
        max_value=3.90,
        value=3.0,
        step=0.01,
        format="%g",
        help="Masukkan nilai akademik sesuai rentang dataset."
    )

with col2:
    physical_activity = st.selectbox(
        "Tingkat Aktivitas Fisik",
        ["Rendah", "Sedang", "Tinggi"]
    )

    social_interaction = st.selectbox(
        "Tingkat Interaksi Sosial",
        ["Rendah", "Sedang", "Tinggi"]
    )


st.divider()


# ==========================================
# 11. FAKTOR PSIKOLOGIS
# ==========================================
st.markdown("""
<div class="section-heading">🧩 Faktor Psikologis</div>
<div class="section-desc">
    Informasi mengenai kondisi stres, kecemasan,
    dan ketergantungan terhadap media sosial.
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    stress_level = st.selectbox(
        "Tingkat Stres",
        [
            "Rendah — Jarang merasa tertekan",
            "Sedang — Terkadang merasa tertekan",
            "Tinggi — Sering merasa tertekan"
        ],
        key="stress_level"
    )

with col2:
    anxiety_level = st.selectbox(
        "Tingkat Kecemasan",
        [
            "Rendah — Jarang merasa cemas",
            "Sedang — Terkadang merasa cemas",
            "Tinggi — Sering merasa cemas"
        ],
        key="anxiety_level"
    )

with col3:
    addiction_level = st.selectbox(
        "Tingkat Ketergantungan Media Sosial",
        [
            "Rendah — Dapat membatasi penggunaan media sosial",
            "Sedang — Terkadang sulit membatasi penggunaan",
            "Tinggi — Sulit mengendalikan penggunaan media sosial"
        ],
        key="addiction_level"
    )


st.divider()


# ==========================================
# 12. MAPPING DATA KATEGORI
# ==========================================

gender_mapping = {
    "Perempuan": 0,
    "Laki-laki": 1
}

social_mapping = {
    "Rendah": 0,
    "Sedang": 1,
    "Tinggi": 2
}

physical_mapping = {
    "Rendah": 0,
    "Sedang": 1,
    "Tinggi": 2
}

# Mapping faktor psikologis
level_mapping = {
    "Rendah": 2,
    "Sedang": 5,
    "Tinggi": 9
}

# Mengambil kategori utama dari pilihan yang disertai keterangan
stress_encoded = level_mapping[stress_level.split(" — ")[0]]
anxiety_encoded = level_mapping[anxiety_level.split(" — ")[0]]
addiction_encoded = level_mapping[addiction_level.split(" — ")[0]]

platform_mapping = {
    "Keduanya": [1, 0, 0],
    "Instagram": [0, 1, 0],
    "TikTok": [0, 0, 1]
}


# ==========================================
# 13. TOMBOL KLASIFIKASI
# ==========================================
st.markdown("""
<div class="result-header">
    <div class="result-title">Siap Melakukan Klasifikasi?</div>
    <div class="result-desc">
        Periksa kembali data yang sudah dimasukkan,
        kemudian tekan tombol di bawah untuk melihat hasilnya.
    </div>
</div>
""", unsafe_allow_html=True)


if st.button("🧠  Klasifikasikan Data Remaja", use_container_width=True):

    # Mengubah durasi menjadi jam desimal
    daily_social_media_hours = konversi_durasi(
        daily_social_media_text
    )

    screen_time_before_sleep = konversi_durasi(
        screen_time_text
    )

    sleep_hours = konversi_durasi(
        sleep_text
    )

    # Memeriksa format durasi
    if (
        daily_social_media_hours is None
        or screen_time_before_sleep is None
        or sleep_hours is None
    ):
        st.error(
            "Format durasi belum benar. "
            "Gunakan format jam:menit, misalnya 05:30."
        )

    # Memeriksa rentang durasi media sosial
    elif not (1.3 <= daily_social_media_hours <= 8.0):
        st.error(
            "Durasi media sosial harus berada "
            "dalam rentang 1,3 sampai 8 jam."
        )

    # Memeriksa rentang screen time
    elif not (0.5 <= screen_time_before_sleep <= 2.8):
        st.error(
            "Screen time sebelum tidur harus berada "
            "dalam rentang 0,5 sampai 2,8 jam."
        )

    # Memeriksa rentang tidur
    elif not (4.1 <= sleep_hours <= 8.6):
        st.error(
            "Durasi tidur harus berada "
            "dalam rentang 4,1 sampai 8,6 jam."
        )

    else:
        # Mengambil encoding platform
        platform_encoded = platform_mapping[platform_usage]

        # Menyusun data berdasarkan nama fitur model
        data_input = {
            "age": age,
            "gender": gender_mapping[gender],
            "daily_social_media_hours": daily_social_media_hours,
            "sleep_hours": sleep_hours,
            "screen_time_before_sleep": screen_time_before_sleep,
            "academic_performance": academic_performance,
            "physical_activity": physical_mapping[physical_activity],
            "social_interaction_level": social_mapping[social_interaction],
            "stress_level": stress_encoded,
            "anxiety_level": anxiety_encoded,
            "addiction_level": addiction_encoded,
            "platform_usage_Both": platform_encoded[0],
            "platform_usage_Instagram": platform_encoded[1],
            "platform_usage_TikTok": platform_encoded[2]
        }

        # Mengikuti urutan fitur pada model
        data = np.array([
            data_input[nama_fitur]
            for nama_fitur in fitur
        ])

        # Melakukan klasifikasi KNN
        prediction = knn(
            X_train,
            y_train,
            data,
            k
        )

        label_map = {
            0: "Tidak Depresi",
            1: "Depresi"
        }

        result = label_map[int(prediction)]

        st.divider()

        st.markdown("""
        <div class="section-heading">
            📊 Hasil Klasifikasi
        </div>
        """, unsafe_allow_html=True)

        if int(prediction) == 1:
            st.error(
                f"**Hasil Klasifikasi: {result}**"
            )
        else:
            st.success(
                f"**Hasil Klasifikasi: {result}**"
            )

        st.markdown("""
        <div class="result-note">
            ⓘ Hasil klasifikasi diperoleh berdasarkan perhitungan
            algoritma K-Nearest Neighbor (KNN) pada data penelitian.
            Hasil ini bukan merupakan diagnosis medis.
        </div>
        """, unsafe_allow_html=True)
