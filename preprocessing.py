# ============================================================
# preprocessing.py - Data Preprocessing
# ============================================================

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import re
import sys

def load_dataset(file_path):
    """Load dataset dari CSV"""
    try:
        df = pd.read_csv(file_path, encoding='latin-1')
        print(f"✓ Dataset berhasil dimuat: {len(df)} data laptop\n")
        return df
    except FileNotFoundError:
        print(f"❌ Error: File '{file_path}' tidak ditemukan!")
        print("   Pastikan file CSV ada di folder yang sama dengan script ini.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error saat membaca file: {e}")
        sys.exit(1)

def extract_storage(memory_str):
    """Ekstrak storage dari string Memory"""
    try:
        if 'TB' in str(memory_str):
            size = float(re.findall(r'(\d+\.?\d*)TB', str(memory_str))[0])
            return size * 1024
        elif 'GB' in str(memory_str):
            size = float(re.findall(r'(\d+)GB', str(memory_str))[0])
            return size
    except:
        pass
    return 0

def extract_cpu_speed(cpu_str):
    """Ekstrak CPU speed dari string CPU"""
    try:
        match = re.search(r'(\d+\.?\d*)GHz', str(cpu_str))
        return float(match.group(1)) if match else 2.0
    except:
        return 2.0

def preprocess_data(df):
    """Preprocessing data laptop"""
    try:
        # Ekstrak RAM
        df['RAM_GB'] = df['Ram'].str.extract('(\d+)').astype(float)
        
        # Ekstrak Storage
        df['Storage_GB'] = df['Memory'].apply(extract_storage)
        
        # Ekstrak CPU Speed
        df['CPU_Speed'] = df['Cpu'].apply(extract_cpu_speed)
        
        # Encode Company
        encoder_company = LabelEncoder()
        df['Company_encoded'] = encoder_company.fit_transform(df['Company'])
        
        # Encode TypeName
        encoder_typename = LabelEncoder()
        df['TypeName_encoded'] = encoder_typename.fit_transform(df['TypeName'])
        
        # Harga dalam Rupiah
        KURS_EURO = 17000
        df['Price_IDR'] = df['Price_euros'] * KURS_EURO
        
        # Pilih fitur
        X = df[['RAM_GB', 'Storage_GB', 'CPU_Speed', 'Inches', 'Company_encoded', 'TypeName_encoded']]
        y = df['Price_IDR']
        
        # Hapus NaN
        X = X.dropna()
        y = y[X.index]
        df = df.loc[X.index]
        
        print(f"✓ Preprocessing selesai: {len(X)} data siap dilatih\n")
        
        return df, X, y, encoder_company, encoder_typename
        
    except KeyError as e:
        print(f"❌ Error: Kolom {e} tidak ditemukan di dataset!")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error saat preprocessing data: {e}")
        sys.exit(1)