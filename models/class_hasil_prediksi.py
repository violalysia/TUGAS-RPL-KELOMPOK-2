class HasilPrediksi:
    def __init__(self, id_prediksi, id_penumpang,
                 id_model, hasil_kepuasan):
        self._id_prediksi = id_prediksi
        self._id_penumpang = id_penumpang
        self._id_model = id_model
        self._hasil_kepuasan = hasil_kepuasan
    def simpan_hasil(self):
        """Simpan hasil ke database."""
        return True

    def get_hasil_prediksi(self):
        return self

    def analisis_faktor_berpengaruh(
            self, model, nama_fitur):
        """Urutkan fitur paling berpengaruh."""
        pasangan = zip(nama_fitur,
                       model.feature_importances_)
        urut = sorted(pasangan,
                      key=lambda p: p[1], reverse=True)
        return [nama for nama, _ in urut]
