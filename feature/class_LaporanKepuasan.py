class LaporanKepuasan:
    def __init__(self, id_laporan, id_user,
                 periode):
        self._id_laporan = id_laporan
        self._id_user = id_user
        self._periode = periode
        self._format_file = "PDF"
    def get_laporan_kepuasan(self):
        return self

    def preview_laporan(self):
        return f"Preview laporan {self._periode}"

    def buat_laporan_pdf(self):
        """Buat berkas PDF (mis. reportlab)."""
        return f"laporan_{self._periode}.pdf"
