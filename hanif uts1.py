

nilai_mahasiswa = [70, 80, 90, 75, 85]


print("Daftar Nilai :", nilai_mahasiswa)


nilai_mahasiswa.append(95)

print("\nSetelah tambah nilai 95 :")
print(nilai_mahasiswa)


index = nilai_mahasiswa.index(80)
nilai_mahasiswa[index] = 88

print("\nSetelah nilai 80 diubah menjadi 88 :")
print(nilai_mahasiswa)


nilai_mahasiswa.remove(75)

print("\nSetelah nilai 75 dihapus :")
print(nilai_mahasiswa)


total = 0

for i in nilai_mahasiswa:
    total += i

rata = total / len(nilai_mahasiswa)

print("\nRata-rata nilai :", rata)

print("Nilai tertinggi :", max(nilai_mahasiswa))
print("Nilai terendah :", min(nilai_mahasiswa))