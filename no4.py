siswa = [
    ["Andi", 80],
    ["Budi", 75],
    ["Citra", 90],
    ["Dewi", 65]
]

print("--- Jawaban Soal 4 ---")

print("a) Seluruh data siswa:")
for s in siswa:
    print(f"Nama: {s[0]}, Nilai: {s[1]}")

total_nilai = sum(s[1] for s in siswa)
rata_rata = total_nilai / len(siswa)
print(f"\nb) Rata-rata nilai siswa: {rata_rata}")

siswa_tertinggi = max(siswa, key=lambda x: x[1])
print(f"c) Siswa dengan nilai tertinggi: {siswa_tertinggi[0]} ({siswa_tertinggi[1]})")

print("\nd) Siswa yang lulus (nilai > 75):")
for s in siswa:
    if s[1] > 75:
        print(f"- {s[0]} ({s[1]})")

siswa.append(["Eka", 88])
print("\ne) Data siswa setelah ditambah Eka:")
for s in siswa:
    print(f"Nama: {s[0]}, Nilai: {s[1]}")
    #M Yasin Aldinar I.2410379