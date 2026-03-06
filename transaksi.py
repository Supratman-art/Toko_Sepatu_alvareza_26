from Data import data_sepatu
from Read import lihat_data_sepatu

def beli_sepatu():

    lihat_data_sepatu()

    if len(data_sepatu) == 0:
        print("Sepatu tidak tersedia")
        return

    nomor = int(input("Pilih nomor sepatu yang ingin dibeli: ")) - 1

    if nomor < len(data_sepatu):

        jumlah = int(input("Jumlah yang dibeli: "))

        stok = int(data_sepatu[nomor]["stock"])
        harga = int(data_sepatu[nomor]["harga"])

        if jumlah <= stok:

            total = jumlah * harga

            data_sepatu[nomor]["stock"] = stok - jumlah

            print("\n=== STRUK PEMBELIAN ===")
            print("Sepatu :", data_sepatu[nomor]["model"])
            print("Jumlah :", jumlah)
            print("Total  : Rp", total)
            print("Sisa stok:", data_sepatu[nomor]["stock"])

        else:
            print("Stok tidak cukup!")