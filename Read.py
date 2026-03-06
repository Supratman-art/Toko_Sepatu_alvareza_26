from Data import data_sepatu

def lihat_data_sepatu():
    if len(data_sepatu) == 0:
        print("Belum ada data sepatu.")
    else:
        print("\n=== DATA SEPATU TOKO ===")
        for i, s in enumerate(data_sepatu, start=1):
            print(f"{i}. {s['model']} - {s['merek']} - Rp{s['harga']} - Stock: {s['stock']} - Size: {s['size']} - Warna: {s['warna']}")