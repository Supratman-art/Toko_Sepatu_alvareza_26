from xml.parsers.expat import model

from Data import data_sepatu

def tambah_data_sepatu():
    model = input("Model sepatu: ")
    merek = input("Merek sepatu: ")
    harga = input("Harga sepatu: ")
    stock = input ("Stock sepatu: ")
    size = input("Size sepatu: ")
    warna = input("Warna sepatu: ")

    sepatu = {
        "model": model,
        "merek": merek,
        "harga": harga,
        "stock": stock,
        "size": size,
        "warna": warna
    }

    data_sepatu.append(sepatu)
    print("Data sepatu berhasil ditambahkan!")