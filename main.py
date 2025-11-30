# ============================================================
# main.py - Main Program
# ============================================================

import sys
from utils import clear_screen, input_int
from preprocessing import load_dataset, preprocess_data
from model import train_model, evaluate_model
from prediction import prediksi_harga, rekomendasi_laptop

def show_menu():
    """Menampilkan menu utama"""
    clear_screen()
    print("="*60)
    print("  SISTEM PREDIKSI HARGA LAPTOP - LINEAR REGRESSION")
    print("="*60)
    print("\n📋 MENU UTAMA:")
    print("-" * 60)
    print("  1. Prediksi Harga Laptop")
    print("  2. Rekomendasi Laptop Berdasarkan Budget")
    print("  3. Keluar")
    print("-" * 60)
    return input_int("\nPilih menu (1-3): ", min_val=1, max_val=3)

def main():
    """Fungsi utama program"""
    
    # Load Dataset
    clear_screen()
    print("="*60)
    print("  SISTEM PREDIKSI HARGA LAPTOP - LINEAR REGRESSION")
    print("="*60)
    print("\n📂 Memuat dataset...")
    
    df = load_dataset("laptop_price.csv")
    
    # Preprocessing
    print("🔧 Memproses data...")
    df, X, y, encoder_company, encoder_typename = preprocess_data(df)
    
    # Train Model
    model, X_train, X_test, y_train, y_test = train_model(X, y)
    
    # Evaluasi Model
    evaluate_model(model, X_test, y_test)
    
    input("\nTekan ENTER untuk melanjutkan...")
    
    # Loop Menu Utama
    while True:
        pilihan_menu = show_menu()
        
        if pilihan_menu == 1:
            prediksi_harga(df, model, encoder_company, encoder_typename)
        elif pilihan_menu == 2:
            rekomendasi_laptop(df, model, encoder_company, encoder_typename)
        elif pilihan_menu == 3:
            clear_screen()
            print("="*60)
            print("  Terima kasih telah menggunakan sistem ini!")
            print("="*60)
            sys.exit(0)

if __name__ == "__main__":
    main()