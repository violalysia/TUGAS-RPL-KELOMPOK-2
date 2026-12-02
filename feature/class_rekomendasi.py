class Rekomendasi:
    def __init__(self, id_rekomendasi, id_prediksi):
        self._id_rekomendasi = id_rekomendasi
        self._id_prediksi = id_prediksi
        self._aspek_layanan = ""
        self._saran = []
    def susun_rekomendasi(self, faktor, skor,
                          batas=3):
        """Saran untuk faktor berskor rendah."""
        self._saran = [
            f"Perbaiki kualitas {f}"
            for f in faktor
            if skor.get(f, 5) <= batas]
        return self

    def get_rekomendasi(self):
        return self._saran
