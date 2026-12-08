# 1. Simpan nama dan harga dalam tuple produk, serta tentukan jumlah pembelian
nama_paket = input("Masukkan nama paket: ")
harga_paket = float(input("Masukkan harga paket: "))
jumlah = int(input("Masukkan jumlah pembelian: "))

produk = (nama_paket, harga_paket)
nama, harga = produk

# Validasi sederhana sesuai ketentuan: harga tidak negatif, jumlah positif
if harga < 0 or jumlah <= 0:
    print("Input tidak valid! Harga tidak boleh negatif dan jumlah harus positif.")
else:
    # 2. Hitung subtotal
    subtotal = harga * jumlah

    # 3. Satu if-else untuk diskon 10% jika subtotal minimal Rp150.000
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    # 4. Hitung total bayar
    bayar = subtotal - diskon

    # 5. Tampilkan nota dengan f-string: nama rata kiri, angka rata kanan, 2 desimal
    print("\n=== NOTA PEMBELIAN PAKET PRAKTIKUM ===")
    print(f"{'Nama Paket':<15} : {nama:<20}")
    print(f"{'Jumlah':<15} : {jumlah:>20}")
    print(f"{'Harga':<15} : {harga:>20.2f}")
    print(f"{'Subtotal':<15} : {subtotal:>20.2f}")
    print(f"{'Diskon':<15} : {diskon:>20.2f}")
    print(f"{'Bayar':<15} : {bayar:>20.2f}")