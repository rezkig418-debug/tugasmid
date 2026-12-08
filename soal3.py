# Data masukan (contoh menggunakan Data Uji A)
data = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]

total = 0

# Header tabel dengan kolom sejajar
print(f"{'Nama':<12} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
print("-" * 44)

# Satu loop untuk memproses ketiga tuple dan menghitung total nilai akhir
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<12} {tugas:>8.2f} {kuis:>8.2f} {akhir:>12.2f}")

# Hitung dan tampilkan rata-rata nilai akhir kelas
rata = total / len(data)
print("-" * 44)
print(f"{'Rata-rata Nilai Akhir Kelas':<30} {rata:>12.2f}")