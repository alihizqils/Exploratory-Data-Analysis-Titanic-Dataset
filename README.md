# Titanic Data Engineering Pipeline

Proyek ini mendemonstrasikan proses pembersihan dan transformasi data Titanic menggunakan pendekatan **Modular Programming**. Berbeda dengan analisis data tradisional dalam satu file, proyek ini dipisahkan menjadi beberapa modul untuk meningkatkan skalabilitas dan keterbacaan kode (Clean Code).

## 🛠️ Arsitektur Proyek
- `src/cleaner.py`: Modul khusus untuk penanganan *missing values* dan *outliers*.
- `src/transformer.py`: Modul untuk rekayasa fitur, *encoding*, dan *standardization*.
- `main.py`: Entry point utama untuk menjalankan seluruh *pipeline* secara otomatis.
- `notebooks/`: Berisi eksplorasi awal dan visualisasi data (EDA).

## 📌 Keputusan Teknis Utama
1. **Pemisahan Logika:** Mengisolasi fungsi pembersihan data agar dapat diuji secara mandiri (*Unit Testing ready*).
2. **Automated Pipeline:** Data mentah diproses dan disimpan otomatis ke folder `data/processed/` hanya dengan menjalankan satu perintah.
3. **Robust Cleaning:** Menggunakan metode **IQR** untuk memitigasi dampak anomali pada fitur harga tiket.

## 🚀 Cara Menjalankan
1. Clone repositori: `git clone https://github.com/alihizqils/Exploratory-Data-Analysis-Titanic-Dataset.git`
2. Instal dependensi: `pip install -r requirements.txt`
3. Jalankan pipeline: `python main.py`

---

## 👤 Pengembang
**Ali Hizqil Syauqani**
