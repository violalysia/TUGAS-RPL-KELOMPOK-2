class Penumpang:
    ATRIBUT_WAJIB = [
        "jenis_kelamin", "usia", "tipe_pelanggan",
        "tipe_perjalanan", "kelas_penerbangan",
        "jarak_penerbangan", "skor_wifi",
        "skor_makanan", "skor_kenyamanan_kursi",
        "skor_kebersihan"]

    def __init__(self, id_penumpang, id_user,
                 **atribut):

        self._id_penumpang = id_penumpang
        self._id_user = id_user
        self._atribut = atribut
        # isi: usia, kelas_penerbangan,
        # skor_wifi, skor_makanan, dst.

    def validasi_kelengkapan(self):
        """True jika atribut wajib terisi."""
        return all(
            self._atribut.get(k) not in (None, "")
            for k in self.ATRIBUT_WAJIB)

    def simpan_penumpang(self, data):
        """Simpan data (INSERT ke MySQL)."""
        self._atribut.update(data)
        return True

    def get_penumpang(self):
        return self
