# main.py

from class_data import Barang
from class_process import KasirProcess
from class_view import KasirView

daftar_barang = []

print("PROGRAM KASIR SEDERHANA")

while True:
    try:
        nama = input("Masukkan nama barang: ")

        harga = int(input("Masukkan harga barang: "))
        if harga <= 0:
            raise ValueError

        jumlah = int(input("Masukkan jumlah barang: "))
        if jumlah <= 0:
            raise ValueError

        barang = Barang(nama, harga, jumlah)
        daftar_barang.append(barang)

        ulang = input("Tambah barang lagi? (y/n): ")
        if ulang.lower() != 'y':
            break

    except ValueError:
        print("Input harus berupa angka dan lebih dari 0!")

kasir = KasirProcess()
view = KasirView()

view.tampilkan_barang(daftar_barang)
total = kasir.hitung_total(daftar_barang)
view.tampilkan_total(total)
