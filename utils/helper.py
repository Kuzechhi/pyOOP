def cetak_daftar(obj_list, judul):
    print(f"\n==== {judul} =====")
    for i, obj in enumerate(obj_list, 1):
        print(f"{i}. {obj.info() if hasattr(obj, 'info') else str(obj)}")

    print("=" * 40)


# def sapa(self, nama: str, umur: int) -> str:
#     self.nama = nama
#     self.umur = umur
