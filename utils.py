# ============================================================
# utils.py - Fungsi Utility
# ============================================================

import os
import sys

def clear_screen():
    """Membersihkan terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def input_float(prompt, min_val=0, max_val=None):
    """Input float dengan error handling"""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val:
                print(f"❌ Nilai tidak boleh kurang dari {min_val}!")
                continue
            if max_val and value > max_val:
                print(f"❌ Nilai tidak boleh lebih dari {max_val}!")
                continue
            return value
        except ValueError:
            print("❌ Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\n❌ Program dibatalkan oleh user")
            sys.exit(0)

def input_int(prompt, min_val=1, max_val=None):
    """Input integer dengan error handling"""
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"❌ Nilai tidak boleh kurang dari {min_val}!")
                continue
            if max_val and value > max_val:
                print(f"❌ Nilai tidak boleh lebih dari {max_val}!")
                continue
            return value
        except ValueError:
            print("❌ Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\n❌ Program dibatalkan oleh user")
            sys.exit(0)

def pilih_dari_list(items, title, per_page=10):
    """Fungsi untuk memilih item dari list dengan pagination"""
    items_list = sorted(list(set(items)))
    total_pages = (len(items_list) + per_page - 1) // per_page
    current_page = 0
    
    while True:
        clear_screen()
        print("="*60)
        print(f"  {title}")
        print("="*60)
        print(f"\nHalaman {current_page + 1}/{total_pages}")
        print("-" * 60)
        
        start_idx = current_page * per_page
        end_idx = min(start_idx + per_page, len(items_list))
        
        for i in range(start_idx, end_idx):
            print(f"  {i+1}. {items_list[i]}")
        
        print("-" * 60)
        
        if total_pages > 1:
            print("\nKetik 'n' untuk halaman berikutnya, 'p' untuk sebelumnya")
        
        choice = input(f"\nPilih nomor (1-{len(items_list)}) atau navigasi: ").strip().lower()
        
        if choice == 'n' and current_page < total_pages - 1:
            current_page += 1
            continue
        elif choice == 'p' and current_page > 0:
            current_page -= 1
            continue
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(items_list):
                return items_list[idx]
            else:
                print(f"❌ Pilih nomor antara 1-{len(items_list)}!")
                input("Tekan ENTER untuk coba lagi...")
        except ValueError:
            print("❌ Input tidak valid!")
            input("Tekan ENTER untuk coba lagi...")