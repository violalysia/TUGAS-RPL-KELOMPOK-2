import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

KOLOM_TARGET = "satisfaction"

class Dataset:
    def __init__(self, id_dataset, id_user,
                 nama_file):
        self._id_dataset = id_dataset
        self._id_user = id_user
        self._nama_file = nama_file
        self._jumlah_data = 0
        self._status = "Diunggah"
        self._df = None
        self._data_latih = None
        self._data_uji = None
    def unggah(self, file):
        """Membaca file CSV yang valid."""
        if not self.validasi(file):
            return False
        file.seek(0)
        self._df = pd.read_csv(file)
        self._jumlah_data = len(self._df)
        self._status = "Tersimpan"
        return True

    def validasi(self, file):
        """Cek format CSV & kolom target."""
        try:
            df = pd.read_csv(file)
        except Exception:
            return False
        return (not df.empty) and (
            KOLOM_TARGET in df.columns)

    def prapemrosesan(self, opsi):
        """Bersihkan, encoding, split data."""
        df = self._df.drop_duplicates().dropna()
        kolom_teks = df.select_dtypes(
            include="object").columns
        for kolom in kolom_teks:
            df[kolom] = LabelEncoder() \
                .fit_transform(df[kolom])
        x = df.drop(columns=[KOLOM_TARGET])
        y = df[KOLOM_TARGET]
        rasio = opsi.get("rasio_data_uji", 0.2)
        x_latih, x_uji, y_latih, y_uji = \
            train_test_split(x, y, test_size=rasio,
                             random_state=42)
        self._data_latih = (x_latih, y_latih)
        self._data_uji = (x_uji, y_uji)
        self._status = "Terproses"
        return True

    def get_data_latih(self):
        return self._data_latih

    def get_data_uji(self):
        return self._data_uji
