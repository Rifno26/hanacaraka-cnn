# ✍️ Hanacaraka CNN

**Hanacaraka CNN** adalah proyek *Deep Learning* dan *Computer Vision* berbasis **Convolutional Neural Network (CNN)** untuk mengenali dan mengklasifikasikan karakter **Aksara Jawa (Hanacaraka)**. Proyek ini bertujuan untuk mendukung pelestarian budaya melalui teknologi kecerdasan buatan.

---

## ✨ Fitur Utama
* **Klasifikasi Aksara Jawa:** Mengenali karakter Hanacaraka menggunakan arsitektur CNN yang telah dilatih.
* **Antarmuka Aplikasi (`app/`):** Antarmuka untuk menguji dan memprediksi gambar aksara secara langsung.
* **Evaluasi & Perhitungan Dataset:** Skrip `hitung_dataset.py` untuk membantu analisis dan pengecekan distribusi dataset.
* **Repositori Bersih:** Folder dataset mentah dikecualikan menggunakan `.gitignore` agar ukuran repositori tetap ringan dan optimal.

---

## 🛠️ Teknologi yang Digunakan

| Komponen | Teknologi |
| :--- | :--- |
| **Bahasa Pemrograman** | Python |
| **Deep Learning / AI** | TensorFlow / Keras (CNN) |
| **Pengolahan Citra** | OpenCV / NumPy |
| **Version Control** | Git & GitHub |

---

## 📂 Struktur Proyek

```text
hanacaraka-cnn/
├── app/                 # Aplikasi antarmuka untuk pengujian model
├── model/               # File model CNN yang telah dilatih
├── hitung_dataset.py    # Skrip untuk menghitung/menganalisis jumlah dataset
├── .gitignore           # Mengecualikan folder dataset & file sementara
└── README.md            # Dokumentasi proyek
