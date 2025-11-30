# ============================================================
# prediction.py - Prediction Functions
# ============================================================

import pandas as pd
import re
from utils import clear_screen, input_float, input_int, pilih_dari_list

def prediksi_harga(df, model, encoder_company, encoder_typename):
    """Fungsi untuk prediksi harga laptop"""
    
    # 1. Pilih Merek
    merek_input = pilih_dari_list(df['Company'], "PILIH MEREK LAPTOP")
    
    # 2. Pilih TypeName
    clear_screen()
    print("="*60)
    print(f"  PREDIKSI HARGA - {merek_input.upper()}")
    print("="*60)
    print("\n📋 Pilih Tipe Laptop:")
    print("-" * 60)
    
    typename_list = sorted(df['TypeName'].unique())
    for i, typename in enumerate(typename_list, 1):
        print(f"  {i}. {typename}")
    print("-" * 60)
    
    typename_pilihan = input_int(
        f"\nPilih nomor (1-{len(typename_list)}): ",
        min_val=1,
        max_val=len(typename_list)
    )
    typename_input = typename_list[typename_pilihan - 1]
    
    # 3. Pilih CPU
    cpu_input = pilih_dari_list(df['Cpu'], "PILIH PROCESSOR (CPU)")
    
    # Extract CPU Speed dari pilihan CPU
    match = re.search(r'(\d+\.?\d*)GHz', cpu_input)
    cpu_speed = float(match.group(1)) if match else 2.0
    
    # 4. Input spesifikasi lainnya
    clear_screen()
    print("="*60)
    print(f"  PREDIKSI HARGA - {merek_input.upper()}")
    print("="*60)
    print(f"\n✓ Merek : {merek_input}")
    print(f"✓ Tipe  : {typename_input}")
    print(f"✓ CPU   : {cpu_input}\n")
    
    print("📝 Masukkan Spesifikasi Lainnya:")
    print("-" * 60)

    ram = input_float("RAM (GB)            [contoh: 8]    : ", min_val=1, max_val=128)
    storage = input_float("Storage (GB)        [contoh: 256]  : ", min_val=1, max_val=10000)
    inches = input_float("Ukuran Layar (inch) [contoh: 15.6] : ", min_val=10, max_val=30)

    try:
        merek_encoded = encoder_company.transform([merek_input])[0]
        typename_encoded = encoder_typename.transform([typename_input])[0]

        # Data input jadi fitur model
        data_baru = pd.DataFrame([{
            'RAM_GB': ram,
            'Storage_GB': storage,
            'CPU_Speed': cpu_speed,
            'Inches': inches,
            'Company_encoded': merek_encoded,
            'TypeName_encoded': typename_encoded
        }])

        # Prediksi harga
        hasil = model.predict(data_baru)[0]

        clear_screen()
        print("="*60)
        print("  HASIL PREDIKSI")
        print("="*60)
        print(f"\n📱 Merek        : {merek_input}")
        print(f"📦 Tipe         : {typename_input}")
        print(f"⚙️  CPU          : {cpu_input}")
        print(f"💾 RAM          : {int(ram)} GB")
        print(f"💿 Storage      : {int(storage)} GB")
        print(f"📺 Layar        : {inches} inch")
        print("\n" + "-"*60)
        print(f"\n💰 HARGA PREDIKSI: Rp {int(hasil):,}")
        print("\n" + "="*60)
        
    except Exception as e:
        print(f"\n❌ Error saat melakukan prediksi: {e}")

    input("\nTekan ENTER untuk kembali ke menu...")

def rekomendasi_laptop(df, model, encoder_company, encoder_typename):
    """Fungsi untuk rekomendasi laptop berdasarkan budget"""
    clear_screen()
    print("="*60)
    print("  REKOMENDASI LAPTOP BERDASARKAN BUDGET")
    print("="*60)
    
    budget = input_float("\n💰 Masukkan budget Anda (Rp): ", min_val=1000000)
    
    print("\n🔍 Mencari laptop terbaik untuk budget Anda...")
    
    try:
        # Prediksi harga untuk semua laptop di dataset
        X = df[['RAM_GB', 'Storage_GB', 'CPU_Speed', 'Inches', 'Company_encoded', 'TypeName_encoded']]
        df_copy = df.copy()
        df_copy['Predicted_Price'] = model.predict(X)
        
        # Filter laptop yang sesuai budget (± 15%)
        tolerance = budget * 0.15
        filtered = df_copy[
            (df_copy['Predicted_Price'] >= budget - tolerance) & 
            (df_copy['Predicted_Price'] <= budget + tolerance)
        ].copy()
        
        if len(filtered) == 0:
            print(f"\n❌ Tidak ada laptop yang sesuai dengan budget Rp {budget:,}")
            print("   Coba dengan budget yang berbeda.")
        else:
            # Sort by value (RAM + Storage - Price)
            filtered['Score'] = (
                filtered['RAM_GB'] * 1000 + 
                filtered['Storage_GB'] - 
                filtered['Predicted_Price'] / 10000
            )
            filtered = filtered.sort_values('Score', ascending=False).head(5)
            
            clear_screen()
            print("="*60)
            print("  TOP 5 REKOMENDASI LAPTOP")
            print("="*60)
            print(f"\n💰 Budget Anda: Rp {budget:,}\n")
            
            for idx, (i, row) in enumerate(filtered.iterrows(), 1):
                print(f"\n{'='*60}")
                print(f"  REKOMENDASI #{idx}")
                print(f"{'='*60}")
                print(f"📱 Merek       : {row['Company']}")
                print(f"📦 Product     : {row['Product']}")
                print(f"🏷️  Tipe        : {row['TypeName']}")
                print(f"💾 RAM         : {int(row['RAM_GB'])} GB")
                print(f"💿 Storage     : {int(row['Storage_GB'])} GB")
                print(f"⚡ CPU         : {row['Cpu']}")
                print(f"📺 Layar       : {row['Inches']} inch")
                print(f"🖥️  Resolusi    : {row['ScreenResolution']}")
                print(f"💰 Harga       : Rp {int(row['Predicted_Price']):,}")
                
                selisih = row['Predicted_Price'] - budget
                if selisih > 0:
                    print(f"   (Lebih Rp {int(abs(selisih)):,} dari budget)")
                else:
                    print(f"   (Hemat Rp {int(abs(selisih)):,} dari budget)")
            
            print(f"\n{'='*60}")
            
    except Exception as e:
        print(f"\n❌ Error saat mencari rekomendasi: {e}")
    
    input("\nTekan ENTER untuk kembali ke menu...")