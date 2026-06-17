import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Konfigurasi halaman utama Streamlit
st.set_page_config(page_title="Sistem Rekomendasi Tanaman", page_icon="🌱", layout="centered")

# Fungsi untuk memuat model dengan fitur caching agar performa aplikasi cepat
@st.cache_resource
def load_model():
    with open('model.pkl', 'rb') as file:
        return pickle.load(file)

# Memuat model yang sudah dilatih
try:
    model = load_model()
except FileNotFoundError:
    st.error("File 'model.pkl' tidak ditemukan. Pastikan file model berada di folder yang sama dengan app.py")
    st.stop()

# Header Aplikasi
st.title("🌱 Sistem Rekomendasi Tanaman (AI)")
st.write("Masukkan parameter kondisi tanah dan lingkungan di bawah ini untuk mendapatkan **Top 3** rekomendasi tanaman terbaik.")

# Membuat Form Input menggunakan struktur Kolom agar UI terlihat rapi dan informatif
st.subheader("📋 Form Parameter Lingkungan")
col1, col2 = st.columns(2)

with col1:
    n_input = st.number_input("Rasio Nitrogen ($N$)", min_value=0, max_value=200, value=90)
    p_input = st.number_input("Rasio Fosfor ($P$)", min_value=0, max_value=200, value=42)
    k_input = st.number_input("Rasio Kalium ($K$)", min_value=0, max_value=200, value=43)
    ph_input = st.number_input("Nilai $pH$ Tanah", min_value=0.0, max_value=14.0, value=6.5, step=0.1)

with col2:
    temp_input = st.number_input("Suhu (°C)", min_value=0.0, max_value=60.0, value=20.8, step=0.1)
    hum_input = st.number_input("Kelembapan (%)", min_value=0.0, max_value=100.0, value=82.0, step=0.1)
    rain_input = st.number_input("Curah Hujan (mm)", min_value=0.0, max_value=500.0, value=202.9, step=0.1)

# Tombol untuk melakukan Prediksi
if st.button("Mulai Rekomendasi", type="primary"):
    # Menyusun input menjadi array 2 dimensi sesuai dengan format model sklearn
    input_data = np.array([[n_input, p_input, k_input, temp_input, hum_input, ph_input, rain_input]])
    
    # Mengambil nilai probabilitas untuk masing-masing kelas tanaman menggunakan .predict_proba()
    probabilities = model.predict_proba(input_data)[0]
    class_names = model.classes_
    
    # Membuat DataFrame untuk menampung seluruh hasil kelas beserta probabilitasnya
    all_predictions = pd.DataFrame({
        'Tanaman': class_names,
        'Probabilitas (%)': probabilities * 100
    })
    
    # Mengurutkan dari probabilitas tertinggi dan mengambil posisi Top 3 teratas
    top_3_crops = all_predictions.sort_values(by='Probabilitas (%)', ascending=False).head(3).reset_index(drop=True)
    
    # Menampilkan Rekomendasi Utama teratas
    rekomendasi_utama = top_3_crops.loc[0, 'Tanaman'].capitalize()
    st.success(f"🏆 Rekomendasi Utama: **{rekomendasi_utama}** ({top_3_crops.loc[0, 'Probabilitas (%)']:.2f}%)")
    
    # Tampilan Output Informatif Bagian 1: Tabel Interaktif
    st.markdown("### 📊 Detail Ranking Top 3")
    st.dataframe(
        top_3_crops.style.format({'Probabilitas (%)': '{:.2f}%'}),
        use_container_width=True
    )
    
    # Tampilan Output Informatif Bagian 2: Bar Chart Kecil
    st.markdown("### 📈 Visualisasi Probabilitas")
    chart_data = top_3_crops.set_index('Tanaman')
    st.bar_chart(chart_data, use_container_width=True)