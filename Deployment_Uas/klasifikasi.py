
# 1. Import library
import pandas as pd
import numpy as np
import joblib

# 2. Load dataset training
df = pd.read_csv('DATASET_TRAINING_BENAR.csv')

print("Dataset berhasil dimuat!")
print("Jumlah data training:", len(df))


# 3. Menentukan atribut untuk perhitungan KNN
fitur = [
    'age',
    'gender',
    'daily_social_media_hours',
    'sleep_hours',
    'screen_time_before_sleep',
    'academic_performance',
    'physical_activity',
    'social_interaction_level',
    'stress_level',
    'anxiety_level',
    'addiction_level',
    'platform_usage_Both',
    'platform_usage_Instagram',
    'platform_usage_TikTok'
]


# 4. Mengambil data fitur, ID, dan label training
X_train = df[fitur].values
id_train = df['id'].values
y_train = df['depression_label'].values

print("\nJumlah fitur:", len(fitur))
print("Jumlah data training:", len(X_train))


# 5. Menentukan nilai K
k = 5


# 6. Memasukkan data testing
# Urutan kolom:
# ID, 14 fitur, label aktual

data_testing = [
    [711, 13, 1, 6.2, 8.6, 1.8, 2.19, 0.7, 2, 8, 4, 7, 0, 1, 0, 0],
    [1100, 15, 0, 7.8, 4.6, 3.0, 2.44, 1.4, 1, 8, 10, 6, 0, 1, 0, 1]
]

# Menentukan nama kolom data testing
kolom_testing = ['id'] + fitur + ['depression_label']

# Mengubah data testing menjadi DataFrame
df_testing = pd.DataFrame(
    data_testing,
    columns=kolom_testing
)

# Mengambil fitur, ID, dan label testing
X_test = df_testing[fitur].values
id_test = df_testing['id'].values
y_test = df_testing['depression_label'].values

print("\nJumlah data testing:", len(X_test))


# 7. Fungsi Euclidean Distance
def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))


# 8. Fungsi menghitung jarak data
def hitung_jarak(X_train, id_train, y_train, x_test):

    hasil_jarak = []

    for i in range(len(X_train)):
        jarak = euclidean_distance(x_test, X_train[i])

        hasil_jarak.append([
            id_train[i],
            y_train[i],
            jarak
        ])

    # Mengurutkan jarak dari terkecil
    hasil_jarak.sort(key=lambda x: x[2])

    return hasil_jarak


# 9. Fungsi klasifikasi KNN Native
def klasifikasi_knn(X_train, id_train, y_train, x_test, k):

    jarak = hitung_jarak(
        X_train,
        id_train,
        y_train,
        x_test
    )

    # Mengambil K tetangga terdekat
    tetangga = jarak[:k]

    # Proses voting
    voting = {}

    for data in tetangga:
        label = int(data[1])
        voting[label] = voting.get(label, 0) + 1

    # Menentukan kelas dengan suara terbanyak
    prediksi = max(voting, key=voting.get)

    return tetangga, voting, prediksi


# 10. Melakukan klasifikasi data testing
hasil_klasifikasi = []

print("\n====================================")
print("HASIL KLASIFIKASI DATA TESTING")
print("====================================")

for i in range(len(X_test)):

    tetangga, voting, prediksi = klasifikasi_knn(
        X_train,
        id_train,
        y_train,
        X_test[i],
        k
    )

    label_asli = int(y_test[i])

    nama_label = {
        0: "Tidak Depresi",
        1: "Depresi"
    }

    print(f"\nID Data Testing: {id_test[i]}")
    print("Label Aktual:", nama_label[label_asli])
    print("Hasil Prediksi:", nama_label[int(prediksi)])

    print("\n5 Tetangga Terdekat:")

    for tetangga_data in tetangga:
        print(
            f"ID: {tetangga_data[0]} | "
            f"Label: {nama_label[int(tetangga_data[1])]} | "
            f"Jarak: {tetangga_data[2]:.4f}"
        )

    print("\nHasil Voting:")

    for label, jumlah in voting.items():
        print(f"{nama_label[label]}: {jumlah} suara")

    hasil_klasifikasi.append({
        'id': id_test[i],
        'label_aktual': label_asli,
        'hasil_prediksi': int(prediksi),
        'keterangan_aktual': nama_label[label_asli],
        'keterangan_prediksi': nama_label[int(prediksi)]
    })


# 11. Menyimpan hasil klasifikasi ke CSV
df_hasil = pd.DataFrame(hasil_klasifikasi)

df_hasil.to_csv(
    'hasil_klasifikasi.csv',
    index=False
)


# 12. Menyimpan model KNN Native
model = {
    'X_train': X_train,
    'id_train': id_train,
    'y_train': y_train,
    'fitur': fitur,
    'k': k
}

joblib.dump(model, 'model_knn.pkl')


# 13. Informasi akhir
print("\n====================================")
print("PROSES KLASIFIKASI SELESAI")
print("====================================")

print("Jumlah data training:", len(X_train))
print("Jumlah data testing:", len(X_test))
print("Jumlah fitur:", len(fitur))
print("Nilai K:", k)
print("Model tersimpan: model_knn.pkl")
print("Hasil tersimpan: hasil_klasifikasi.csv")
