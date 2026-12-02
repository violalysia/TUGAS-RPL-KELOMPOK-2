class KeputusanBisnis:
    def __init__(self, id_keputusan, id_user):
        self._id_keputusan = id_keputusan
        self._id_user = id_user
        self._aspek_layanan = ""
        self._tindakan_perbaikan = ""
        self._status = "Draft"
    def identifikasi_aspek_layanan(self, hasil):
        """Aspek dengan ketidakpuasan terbanyak."""
        self._aspek_layanan = max(hasil, key=hasil.get)
        return self._aspek_layanan

    def tentukan_tindakan_perbaikan(self):
        self._tindakan_perbaikan = (
            f"Tingkatkan layanan {self._aspek_layanan}")
        return self._tindakan_perbaikan

    def simpan_keputusan(self, data):
        """Simpan keputusan bisnis."""
        self._status = "Tersimpan"
        return True
