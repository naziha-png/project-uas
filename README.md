Nama        : Naziha Raiqi Aribino
NIM         : 312510232
Kelas       : TI. 25. A2
Mata Kuliah : Pengantar Pemrograman
Dosen       : (Isi nama dosen)
Jenis Tugas : Project UAS

# Project UAS Pengantar Pemrograman
## Program Kasir Sederhana Menggunakan Python (OOP & Modular)

## Video Dokumentasi dan Demo Program 📌📌📌
https://youtu.be/KIBc5iFMVpg?si=4L5rTLySW6o2Po8T

## Deskripsi Program
Program ini merupakan program kasir sederhana yang dibuat menggunakan bahasa pemrograman Python. Program ini bertujuan untuk membantu proses perhitungan transaksi pembelian dengan menerima input data barang dari pengguna, melakukan validasi input, menghitung subtotal dan total belanja, serta menampilkan hasil dalam bentuk tabel sederhana pada terminal. Program ini dibuat untuk memenuhi Tugas UAS Mata Kuliah Bahasa Pemrograman dengan menerapkan konsep Object Oriented Programming (OOP), modular programming, serta validasi input menggunakan exception.

## Struktur Folder dan File
project_kasir/
├── data.py        (class data barang)
├── process.py     (class proses / logika program)
├── view.py        (class tampilan output)
└── main.py        (program utama)

## Penjelasan Class
Class Barang pada file data.py berfungsi sebagai class data yang menyimpan informasi barang berupa nama, harga, dan jumlah beli. Class ini memiliki method subtotal() untuk menghitung total harga per barang.

Class KasirProcess pada file process.py berfungsi sebagai class process yang mengelola logika program, menyimpan data barang ke dalam list, melakukan validasi input menggunakan exception, serta menghitung total belanja.

Class KasirView pada file view.py berfungsi sebagai class view yang menampilkan daftar barang dalam bentuk tabel dan menampilkan total pembayaran tanpa melakukan proses perhitungan.

File main.py merupakan program utama yang menghubungkan seluruh class, meminta input dari pengguna, menangani kesalahan input menggunakan try-except, menjalankan proses perhitungan, dan menampilkan hasil akhir.

## Alur Kerja Program
1. Program dijalankan melalui file main.py
2. Pengguna memasukkan nama barang, harga, dan jumlah beli
3. Program melakukan validasi input
4. Data barang disimpan ke dalam list
5. Program menampilkan tabel daftar belanja
6. Program menghitung dan menampilkan total pembayaran

## Cara Menjalankan Program
Jalankan perintah berikut pada terminal:
python main.py

## Kesimpulan
Program kasir sederhana ini telah memenuhi ketentuan Tugas UAS Bahasa Pemrograman, yaitu menggunakan konsep OOP, modular programming, validasi input, serta menampilkan output dengan jelas.
