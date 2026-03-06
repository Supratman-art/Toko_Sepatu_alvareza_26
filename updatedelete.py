from Data import data_sepatu
from Read import lihat_data_sepatu

def edit_data_sepatu():
    lihat_data_sepatu()

    if len(data_sepatu) > 0:
        nomor = int(input("Pilih nomor sepatu: ")) - 1

        if nomor < len(data_sepatu):
            model = input("Model sepatu baru: ")
            merek = input("Merek baru: ")
            harga = input("Harga baru: ")
            stock = input("Stock baru: ")
            size = input("Size baru: ")
            warna = input("Warna baru: ")

            data_sepatu[nomor]["model"] = model
            data_sepatu[nomor]["merek"] = merek
            data_sepatu[nomor]["harga"] = harga
            data_sepatu[nomor]["stock"] = stock
            data_sepatu[nomor]["size"] = size
            data_sepatu[nomor]["warna"] = warna

            print("Data sepatu berhasil diupdate!")

def hapus_data_sepatu():
    lihat_data_sepatu()

    if len(data_sepatu) > 0:
        nomor = int(input("Pilih nomor yang dihapus: ")) - 1

        if nomor < len(data_sepatu):
            data_sepatu.pop(nomor)
            print("Data sepatu berhasil dihapus!")