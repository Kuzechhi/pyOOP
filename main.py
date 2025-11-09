from models.mahasiswa import Mahasiswa
from models.dosen import Dosen
from models.matakuliah import MataKuliah
from utils.helper import cetak_daftar

mk1 = MataKuliah("IF101", "pemrograman dasar ", 3)
mk2 = MataKuliah("IF202", "Struktur data", 4)
mk3 = MataKuliah("IF303", "basis data", 3)

# dosen
dosen1 = Dosen("1978564", "Dr. Budi S., M.Kom", "Malang", "084657825", "rektor")
dosen2 = Dosen("63457238", "Dr. Yanto M.Pd", "surakarta", "08645637451", "Wakil Rektor")

mhs1 = Mahasiswa(
    "2582656", "Dedi andriani", "bandung", "08538646", "teknik elektro", "2024-2025"
)
mhs2 = Mahasiswa(
    "26538749", "Andi Mulya", "jakarta", "08567438", "teknik kimia", 2022 - 2023
)
mhs3 = Mahasiswa(
    "76354829",
    "Budi Haryanto",
    "pandeglang",
    "08645745",
    "teknik industri",
    2025 - 2026,
)

dosen1.tambah_mahasiswa_bimbingan(mhs1)
dosen1.tambah_mahasiswa_bimbingan(mhs2)
dosen2.tambah_mahasiswa_bimbingan(mhs3)

# input nilai
mhs1.tambah_nilai(mk1, 85)
mhs1.tambah_nilai(mk2, 78)
mhs1.tambah_nilai(mk3, 92)

mhs2.tambah_nilai(mk1, 70)
mhs2.tambah_nilai(mk2, 87)

mhs3.tambah_nilai(mk1, 60)
mhs3.tambah_nilai(mk3, 75)

# output
cetak_daftar([dosen1, dosen2], "daftar dosen")
cetak_daftar([mhs1, mhs2, mhs3], "DAFTAR MAHASISWA")

# detail
print(f"\n-----transkrip {mhs1.nama}----")
for n in mhs1._nilai_list:
    print(n)
print(f"IPK: {mhs1.hitung_ipk()}")

# ---
print(f"\n-----transkrip {mhs2.nama}----")
for n in mhs2._nilai_list:
    print(n)
print(f"IPK: {mhs2.hitung_ipk()}")

# ----
print(f"\n-----transkrip {mhs3.nama}----")
for n in mhs3._nilai_list:
    print(n)
print(f"IPK: {mhs3.hitung_ipk()}")


# daftrar bimbingan
print(f"\ndosen {dosen1.nama} membimbing: ")
for m in dosen1.daftar_bimbingan():
    print(f" - {m}")
