stok = 0
jumlah_transaksi = 0

print("=== APLIKASI STOK BARANG ===")
print("1. Lihat stok")
print("2. Tambah stok")
print("3. Kurangi stok")
print("0. Keluar")

while True:
    pilihan = int(input("Pilih menu: "))

    if pilihan == 0:
        break

    elif pilihan == 1:
        print(f"Stok saat ini: {stok} barang")

    elif pilihan == 2:
        jumlah = int(input("Masukkan jumlah penambahan: "))

        if jumlah > 0:
            stok += jumlah
            jumlah_transaksi += 1
            print("Stok berhasil ditambahkan.")
        else:
            print("Jumlah harus lebih dari 0.")

    elif pilihan == 3:
        jumlah = int(input("Masukkan jumlah pengurangan: "))

        if jumlah > 0:
            if jumlah <= stok:
                stok -= jumlah
                jumlah_transaksi += 1
                print("Stok berhasil dikurangi.")
            else:
                print("Stok tidak mencukupi.")
        else:
            print("Jumlah harus lebih dari 0.")

    else:
        print("Pilihan tidak tersedia.")

print("\n=== REKAP AKHIR ===")
print("Sisa stok:", stok)
print("Jumlah transaksi:", jumlah_transaksi)
print("Program selesai.")