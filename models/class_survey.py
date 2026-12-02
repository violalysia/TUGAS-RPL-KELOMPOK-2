class Survey:
    def __init__(self, id_survey, id_penumpang,
                 skor_pelayanan_kru, skor_fasilitas,
                 skor_ketepatan_waktu, komentar=""):
        self._id_survey = id_survey
        self._id_penumpang = id_penumpang
        self._skor_pelayanan_kru = skor_pelayanan_kru
        self._skor_fasilitas = skor_fasilitas
        self._skor_ketepatan_waktu = \
            skor_ketepatan_waktu
        self._komentar = komentar
    def validasi_kelengkapan(self):
        """True jika semua skor terisi."""
        return None not in (
            self._skor_pelayanan_kru,
            self._skor_fasilitas,
            self._skor_ketepatan_waktu)

    def simpan_survey(self, data):
        """Simpan survei ke database."""
        return True
