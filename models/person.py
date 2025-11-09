class Person:
    def __init__(self, nid, nama, alamat, no_telp) -> None:
        self._nid = nid
        self._nama = nama
        self._alamat = alamat
        self._no_telp = no_telp

    #getter gette
    @property
    def nid(self):
        return self._nid
    
    @property
    def nama(self):
        return self._nama

    @nama.setter
    def nama(self, nama_baru):
        self._nama = nama_baru

    def info(self):
        return f"{self.__class__.__name__}: {self._nama} ({self._nid})"

