# TUGAS-RPL-KELOMPOK-2

# TUGAS-RPL-KELOMPOK-2

# Klasifikasi Tingkat Kepuasan Penumpang Maskapai Penerbangan

Aplikasi web untuk mengklasifikasikan tingkat kepuasan penumpang maskapai penerbangan menggunakan algoritma **Decision Tree** (Python Flask, scikit-learn, pandas, dan MySQL). Repository ini dibuat untuk memenuhi **Tugas 10 (Konstruksi & Implementasi Perangkat Lunak)** dan **Tugas 11 (GitHub & Version Control)** mata kuliah Rekayasa Perangkat Lunak — Universitas Indraprasta PGRI (UNINDRA).

---

## Anggota Tim & Pembagian Branch (Kelompok 2)

| Nama Anggota | NPM | Modul / Class yang Dikerjakan | Branch GitHub |
| **Ananda Chairu Fadli** | 1869 | Class 1–3 (`User`, `Dataset`, `ModelDecisionTree`) | `feature/user-dataset-model` |
| **Nasywa Okzanis Rina** | 1902 | Class 4–5 (`EvaluasiModel`, `Penumpang`) | `feature/evaluasi-penumpang` |
| **Putri Viola Elysia** | 1894 | Class 6–7 (`Survey`, `HasilPrediksi`) | `feature/survey-prediksi` |
| **Desyta Parida Pitriawati** | 1859 | Class 8–10 (`Rekomendasi`, `KeputusanBisnis`, `LaporanKepuasan`) | `feature/rekomendasi-laporan` |

## Struktur Repository

```text
TUGAS-RPL-KELOMPOK-2/
├── README.md                                 # Dokumentasi proyek & pembagian tim
└── models/                                   # Implementasi 10 Class Entitas (Python)
    ├── class_user.py                         # Class 1: User (autentikasi & hak akses)
    ├── class_dataset.py                      # Class 2: Dataset (validasi & pra-pemrosesan CSV)
    ├── class_model_decision_tree.py          # Class 3: ModelDecisionTree (pelatihan & prediksi)
    ├── class_evaluasi_model.py               # Class 4: EvaluasiModel (akurasi, presisi, recall, F1)
    ├── class_penumpang.py                    # Class 5: Penumpang (data & skor layanan penumpang)
    ├── class_survey.py                       # Class 6: Survey (tanggapan survei kepuasan)
    ├── class_hasil_prediksi.py               # Class 7: HasilPrediksi (hasil klasifikasi & fitur utama)
    ├── class_rekomendasi.py                  # Class 8: Rekomendasi (saran perbaikan layanan)
    ├── class_keputusan_bisnis.py             # Class 9: KeputusanBisnis (catatan kebijakan strategis)
    └── class_laporan_kepuasan.py             # Class 10: LaporanKepuasan (pratinjau & cetak PDF)
