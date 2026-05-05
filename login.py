# ─────────────────────────────────────────
#  login.py — Gerbang Utama Sistem Login
# ─────────────────────────────────────────

import sys

# Import database user dari cup_db.py
from cup_db import user_db

# Import fungsi menu dari tools.py
from tools import menu_utama

# ── Kode warna ANSI ──
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
DIM    = "\033[2m"

# ── Banner judul ──
def tampil_banner():
    print(f"\n{CYAN}{BOLD}{'═'*40}{RESET}")
    print(f"{CYAN}{BOLD}{'  SISTEM LOGIN  '.center(40)}{RESET}")
    print(f"{CYAN}{BOLD}{'  Termux Edition  '.center(40)}{RESET}")
    print(f"{CYAN}{BOLD}{'═'*40}{RESET}\n")

# ── Main program ──
def main():
    tampil_banner()

    percobaan = 0        # Hitung jumlah percobaan login
    maks_coba = 3        # Batas maksimal percobaan

    # Loop login terus sampai berhasil atau melebihi batas
    while True:
        # Cek apakah sudah melebihi batas percobaan
        if percobaan >= maks_coba:
            print(f"\n  {RED}{BOLD}⛔ Terlalu banyak percobaan gagal!{RESET}")
            print(f"  {RED}   Program dihentikan.{RESET}\n")
            sys.exit()  # Paksa keluar setelah 3x gagal

        # Input username
        username = input(f"  {YELLOW}{BOLD}👤 Username : {RESET}").strip()

        # Input password (ditampilkan biasa karena Termux)
        password = input(f"  {YELLOW}{BOLD}🔑 Password : {RESET}").strip()

        print()  # Baris kosong untuk jarak

        # Cek username ada di database
        if username in user_db:

            # Cek password cocok dengan username tersebut
            if user_db[username] == password:
                # ── Login Berhasil ──
                print(f"  {GREEN}{BOLD}✓ Login berhasil! Selamat datang, {username}!{RESET}")
                print(f"  {DIM}  Mengalihkan ke menu utama...{RESET}\n")

                # Panggil menu_utama dengan status=True (sudah login)
                menu_utama(status=True)
                break  # Keluar dari loop setelah masuk menu

            else:
                # ── Password Salah ──
                percobaan += 1  # Tambah hitungan gagal
                sisa = maks_coba - percobaan
                print(f"  {RED}{BOLD}✗ Password salah!{RESET}", end="  ")
                print(f"{RED}Sisa percobaan: {sisa}{RESET}\n")

        else:
            # ── Username Tidak Ditemukan ──
            percobaan += 1  # Tambah hitungan gagal
            sisa = maks_coba - percobaan
            print(f"  {RED}{BOLD}✗ Username tidak ditemukan!{RESET}", end="  ")
            print(f"{RED}Sisa percobaan: {sisa}{RESET}\n")


# Jalankan program utama
if __name__ == '__main__':
    main()
