class Nilai:
    _konversi = {
        (90, 100): 'A', (80, 89): 'B+', (70, 79): 'B',
        (60, 69): 'C+', (50, 59): 'C', (40, 49): 'D', (0, 39): 'E'
    }
    _bobot = {'A': 4.0, 'B+': 3.5, 'B': 3.0, 'C+': 2.5, 'C': 2.0, 'D': 1.0, 'E': 0.0}

    def __init__(self, matakuliah, nilai_angka):
        self.matakuliah = matakuliah
        self.nilai_angka = nilai_angka
        self.huruf = self._hitung_huruf()

    def _hitung_huruf(self):
        for rentang, huruf in self._konversi.items():
            if rentang[0] <= self.nilai_angka <= rentang[1]:
                return huruf
        return 'E'

    def hitung_mutu(self):
        return self.matakuliah.sks * self._bobot.get(self.huruf, 0.0)
        
    def __str__(self):
        return f"{self.matakuliah.nama}: {self.nilai_angka} -> {self.huruf}"

