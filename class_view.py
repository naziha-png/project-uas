# class_view.py

class KasirView:
    def tampilkan_barang(self, daftar_barang):
        print("\nDAFTAR BELANJA")
        print("-" * 60)
        print(f"{'Nama':15} {'Harga':10} {'Jumlah':10} {'Subtotal':10}")
        print("-" * 60)

        for barang in daftar_barang:
            print(f"{barang.nama:15} {barang.harga:10} {barang.jumlah:10} {barang.subtotal():10}")

        print("-" * 60)

    def tampilkan_total(self, total):
        print(f"TOTAL BAYAR : Rp {total}")
