import pandas as pd
import os
from src.cleaner import clean_data
from src.transformer import transform_data

def main():
    print("--- Pipeline Titanic Dimulai ---")
    
    # 1. Load Data
    raw_path = 'data/raw/Titanic-Dataset.csv'
    if not os.path.exists(raw_path):
        print(f"Error: File {raw_path} tidak ditemukan!")
        return

    df = pd.read_csv(raw_path)
    print(f"Data dimuat: {df.shape[0]} baris.")

    # 2. Proses Cleaning
    df_cleaned = clean_data(df)
    print("Data cleaning selesai.")

    # 3. Proses Transformasi
    df_final = transform_data(df_cleaned)
    print("Data transformasi selesai.")

    # 4. Simpan Hasil
    output_path = 'data/processed/titanic_cleaned.csv'
    df_final.to_csv(output_path, index=False)
    print(f"Hasil disimpan di: {output_path}")
    print("--- Pipeline Selesai Berjalan ---")

if __name__ == "__main__":
    main()