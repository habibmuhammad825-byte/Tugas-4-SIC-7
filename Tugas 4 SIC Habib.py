# List nama siswa
siswa = ["Idoy","Irfan Cukurukuk","El Garut","Zaky Kudus","Habib Keren"]

#Dictionary Nilai Ujian matematika siswa
nilai_siswa = {"Idoy":90,
                    "Irfan Cukurukuk":85,
                    "El Garut":85,
                    "Zaky Kudus":89,
                    "Habib Keren":95 }

print("===Data Nilai siswaiswa===")
print("Nama siswa:", siswa)
print("Nilai Ujian matematika siswa:", nilai_siswa)

# 1. Tambahkan satu siswa baru, hapus satu siswa
siswa.append ("Xylon") #menambahkan siswa baru
siswa.remove ("Idoy") #menghapus satu siswa
print("===Pergantian Daftar Nama siswa===")
print("===Daftar siswa Terbaru===", siswa)

# 2. Cetak Nama siswa Pertama, Terakhir, dan 3 Terakhir
print("\n===Indexing & Slicing===")
print("siswa pertama:", siswa[0])
print("siswa terakhir:", siswa[-1])
print("Tiga siswa Terakhir:", siswa[-3:])

# 3. Cetak Nilai dan Nama siswa
print("\n===Enumerate Siswa===")
for index, nama in enumerate(siswa):
    print(f"nilai{index}: {nama}")

# 4. Ubah nilai salah satu siswa, hapus data siswa yang lain
nilai_siswa["El Garut"] = 86 #ubah nilai El Garut
nilai_siswa.pop("Irfan Cukurukuk")  #hapus Habib Keren
print("\n===Dictionary Setelah Update===")
print(nilai_siswa)

# 5. Ganti key nama siswa tertentu
nilai_siswa["Idoy"] = nilai_siswa.pop("Habib Keren") #ganti nama Idoy menjadi Riski Aul
print("\n===Dictionary Setelah Ganti Key===")
print(nilai_siswa)