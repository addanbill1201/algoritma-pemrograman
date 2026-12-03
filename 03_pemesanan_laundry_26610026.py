jumlah_total = 0
total = 0

while True:
    print("\n===== MENU LAUNDRY =====")
    print("1. Cuci Reguler - Rp5.000/kg")
    print("2. Cuci Express - Rp8.000/kg")
    print("3. Cuci Premium - Rp10.000/kg")
    print("0. Selesai")

    kode = int(input("Masukkan kode pilihan: "))

    if kode == 0:
        break
    elif kode == 1:
        harga = 5000
    elif kode == 2:
        harga = 8000
    elif kode == 3:
        harga = 10000
    else:
        print("Kode salah!")
        continue

    berat = int(input("Masukkan berat cucian (kg): "))

    if berat < 1:
        print("Berat minimal 1 kg!")
        continue

    subtotal = harga * berat
    jumlah_total += berat
    total += subtotal

    print("Subtotal: Rp", subtotal)

if total >= 100000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon

print("\n===== STRUK PEMBAYARAN =====")
print("Jumlah total cucian:", jumlah_total, "kg")
print("Total sebelum diskon: Rp", total)
print("Diskon: Rp", diskon)
print("Total bayar: Rp", total_bayar)