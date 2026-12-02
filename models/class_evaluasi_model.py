from sklearn.metrics import (
    accuracy_score, precision_score,
    recall_score, f1_score, confusion_matrix)

class EvaluasiModel:
    def __init__(self, id_evaluasi, id_model):

        self._id_evaluasi = id_evaluasi
        self._id_model = id_model
        self._akurasi = 0.0
        self._presisi = 0.0
        self._recall = 0.0
        self._f1_score = 0.0
        self._confusion_matrix = ""

    def hitung_metrik(self, y_aktual, y_prediksi):
        """Hitung seluruh metrik evaluasi."""
        self._akurasi = accuracy_score(
            y_aktual, y_prediksi)
        self._presisi = precision_score(
            y_aktual, y_prediksi, average="weighted")
        self._recall = recall_score(
            y_aktual, y_prediksi, average="weighted")
        self._f1_score = f1_score(
            y_aktual, y_prediksi, average="weighted")
        self._confusion_matrix = str(
            confusion_matrix(y_aktual, y_prediksi))
        return True

    def get_hasil_evaluasi(self):
        return self
