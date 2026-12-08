# 1. Terima masukan dari pengguna
nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan kelas: ")

# 2. Bersihkan spasi awal/akhir dan ubah format huruf
nama = nama.strip().title()
kelas = kelas.strip().upper()

# 3. Bentuk kode dari kelas, tanda hubung "-", dan 3 karakter terakhir NIM
kode = kelas + "-" + nim[-3:]

# 4. Tampilkan empat data dengan label yang sejajar
print("\n=== KARTU PESERTA PRAKTIKUM ===")
print(f"{'Nama':<10}: {nama}")
print(f"{'NIM':<10}: {nim}")
print(f"{'Kelas':<10}: {kelas}")
print(f"{'Kode':<10}: {kode}")