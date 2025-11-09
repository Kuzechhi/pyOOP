from .person import Person
from .nilai import Nilai 

class Mahasiswa(Person):
    def __init__(self, nim, nama, alamat, no_telp, prodi, angkatan):
        super().__init__(nim, nama, alamat, no_telp)
        self.prodi = prodi
        self.angkatan = angkatan
        self._nilai_list = []
        self.dosen_wali = None

    def tambah_nilai(self, matkul, nilai_angka):
        nilai = Nilai(matkul, nilai_angka)
        self._nilai_list.append(nilai)

    def hitung_ipk(self):
        if not self._nilai_list:
            return 0.0
        total_sks = sum(n.matakuliah.sks for n in self._nilai_list)
        total_mutu = sum(n.hitung_mutu() for n in self._nilai_list)
        return round(total_mutu / total_sks, 2) if total_sks > 0 else 0.0

    def daftar_nilai(self):
        return [f"{n.matakuliah.nama} ({n.matakuliah.kode}): {n.huruf}" for n in self._nilai_list]

    def info(self):
        ipk = self.hitung_ipk()
        wali = self.dosen_wali.nama if self.dosen_wali else "belum ada"
        return (f"Mahasiswa: {self._nama} ({self._nid})\n"
                f"prodi: {self.prodi}, angkatan: {self.angkatan}\n"
                f"Dosen wali: {wali}\nIPK: {ipk}")



