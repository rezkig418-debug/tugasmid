nama_file = "peserta_praktikum.txt"

# Masukan (contoh menggunakan Data Uji A)
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

# 1. Susun teks awal: satu nama per baris, termasuk '\n' setelah nama terakhir
teks_awal = "\n".join(peserta_awal) + "\n"

# 2. Tulis teks awal ke peserta_praktikum.txt dengan mode 'w' dan encoding UTF-8
with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)

# 3. Tambahkan peserta_baru + '\n' dengan mode 'a' dan encoding UTF-8
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# 4. Baca seluruh isi file dengan mode 'r' dan tampilkan ke layar
with open(nama_file, "r", encoding="utf-8") as file:
    isi_file = file.read()

print(isi_file, end="")