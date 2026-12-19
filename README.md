# 🌱 Sistem Rekomendasi Tanaman (AI)

Aplikasi web interaktif berbasis **Streamlit** dan *Machine Learning* (`scikit-learn`) untuk memberikan **Top 3 rekomendasi tanaman terbaik** berdasarkan parameter kondisi tanah dan lingkungan.

## ✨ Fitur Utama
* **Input Parameter Lengkap:** Mendukung input rasio Nitrogen ($N$), Fosfor ($P$), Kalium ($K$), pH tanah, suhu (°C), kelembapan (%), dan curah hujan (mm).
* **Prediksi Top 3:** Menampilkan rekomendasi utama beserta peringkat 3 tanaman dengan nilai probabilitas tertinggi.
* **Visualisasi Interaktif:** Dilengkapi tabel ranking dan grafik batang (*bar chart*) untuk membandingkan peluang setiap tanaman.

## 📁 Struktur File
Pastikan file berikut berada dalam satu folder yang sama:
* `app.py` — Kode utama aplikasi Streamlit.
* `model.pkl` — File model *Machine Learning* yang sudah dilatih.
* `requirements.txt` — Daftar library Python yang dibutuhkan.

## 🚀 Cara Menjalankan di Komputer Lokal

1. **Clone repositori ini**
   Buka terminal (Command Prompt / PowerShell / Terminal) lalu jalankan:
   ```bash
   git clone https://github.com/alferd06/crop-recommendation.git
   ```

2. **Masuk ke folder proyek**
   ```bash
   cd crop-recommendation
   ```

3. **(Opsional) Buat dan aktifkan virtual environment**
   * **Windows:**
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

4. **Install library yang dibutuhkan**
   ```bash
   pip install -r requirements.txt
   ```
   *(Jika perintah `pip` tidak dikenali, gunakan `python -m pip install -r requirements.txt`).*

5. **Jalankan aplikasi Streamlit**
   ```bash
   streamlit run app.py
   ```
   *(Jika perintah `streamlit` tidak dikenali, gunakan `python -m streamlit run app.py`).*