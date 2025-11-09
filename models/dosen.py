from .person import Person
 
class Dosen(Person):
    def __init__(self, nip, nama, alamat, no_telp, jabatan):
        super().__init__(nip, nama, alamat, no_telp)
        self.jabatan = jabatan
        self._mahasiswa_bimbingan = []

    def tambah_mahasiswa_bimbingan(self, mahasiswa):
        if mahasiswa not in self._mahasiswa_bimbingan:
            self._mahasiswa_bimbingan.append(mahasiswa)
            mahasiswa.dosen_wali = self

    def daftar_bimbingan(self):
        return [m.nama for m in self._mahasiswa_bimbingan]

    def info(self):
        jml_bimbingan = len(self._mahasiswa_bimbingan)
        return (f"Dosen: {self._nama} ({self._nid})\n"
                f"jabatan: {self.jabatan}\n"
                f"jumlah mahasiswa Bimbingan: {jml_bimbingan}")
