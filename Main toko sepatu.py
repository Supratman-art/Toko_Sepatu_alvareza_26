import Create
import Read
import updatedelete

username_benar = "ceo rusdi"
password_benar = "JMK 48"

def login():
    print("=== LOGIN TOKO SEPATU ===")

    while True:
        user = input("Username: ")
        pw = input("Password: ")

        if user == username_benar and pw == password_benar:
            print("Login berhasil!\n")
            break
        else:
            print("Username atau password salah!\n")

def menu():
    while True:
        print("\n===== MENU TOKO SEPATU =====")
        print("1. Tambah Data Sepatu")
        print("2. Lihat Data Sepatu")
        print("3. Edit Data Sepatu")
        print("4. Hapus Data Sepatu")
        print("5. Beli Sepatu")
        print("6. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            Create.tambah_data_sepatu()

        elif pilih == "2":
            Read.lihat_data_sepatu()

        elif pilih == "3":
            updatedelete.edit_data_sepatu()

        elif pilih == "4":
            updatedelete.hapus_data_sepatu()

        elif pilih == "5":
            from transaksi import beli_sepatu
            beli_sepatu()

        elif pilih == "6":
            print("Program selesai.")
            break

        else:
            print("Menu tidak tersedia!")

login()
menu()