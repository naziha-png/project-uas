# class_process.py

class KasirProcess:
    def hitung_total(self, daftar_barang):
        total = 0
        for barang in daftar_barang:
            total += barang.subtotal()
        return total
