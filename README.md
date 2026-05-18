Tentu, aman! Ini dia isi `README.md` untuk project **AI Campus Assistant** yang tadi:

```markdown
# 🎓 AI Campus Assistant Prototype

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-FF4B4B.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine_Learning-F7931E.svg)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57.svg)

## 📌 Deskripsi Project

**AI Campus Assistant** adalah prototipe asisten virtual berbasis web yang dirancang untuk membantu menjawab pertanyaan akademik dan memantau status kolaborasi universitas. 

Project ini dibangun dengan pendekatan ***Simulated AI*** (*Cost-Effective Prototype*). Alih-alih bergantung pada API pihak ketiga yang berbayar, sistem ini memanfaatkan *semantic text matching* dan algoritma *Machine Learning* sederhana untuk mencocokkan pertanyaan pengguna dengan *knowledge base* lokal. Data tersebut diintegrasikan dengan manajemen database SQL untuk memberikan respons yang cepat, akurat, dan sepenuhnya berjalan secara lokal.

## ✨ Fitur Utama

* **Simulated AI Chatbot:** Menghasilkan respons otomatis yang relevan terhadap pertanyaan akademik menggunakan teknik *semantic text matching* berbasis data historis (`data.csv`).
* **Collaboration Status Monitoring:** Fitur khusus untuk melacak dan memvisualisasikan status kolaborasi antar universitas/lembaga menggunakan data dari `campus_status.csv`.
* **Local Database Integration:** Penyimpanan, pengelolaan, dan pengambilan data secara terstruktur menggunakan SQLite (`campus.db`).
* **Interactive UI:** Antarmuka *chatbot* dan *dashboard* yang interaktif dan *user-friendly* dibangun sepenuhnya menggunakan Streamlit.

## 🛠️ Teknologi yang Digunakan

* **Bahasa Pemrograman:** Python
* **Frontend/Dashboard:** Streamlit
* **Machine Learning / NLP:** Scikit-learn (untuk *Semantic Text Matching*)
* **Database:** SQLite
* **Data Manipulation:** Pandas

## 📂 Struktur Direktori

```text
📦 AI Campus Assistant
 ┣ 📜 app.py                  # Script utama aplikasi Streamlit (UI & Logic)
 ┣ 📜 campus.db               # Database SQLite untuk penyimpanan data terstruktur
 ┣ 📜 campus_status.csv       # Dataset status kolaborasi kampus
 ┗ 📜 data.csv                # Dataset 'Knowledge Base' untuk respons AI

```

## 🚀 Cara Instalasi dan Menjalankan Project

Ikuti langkah-langkah di bawah ini untuk menjalankan project secara lokal:

**1. Clone Repositori**

```bash
git clone <link-repo-github-kamu>
cd "AI Campus Assistant"

```

**2. Install Dependensi**
Pastikan Python sudah terinstal di sistem kamu. Mengingat project ini menggunakan Scikit-learn dan Streamlit, install library yang dibutuhkan dengan perintah berikut:

```bash
pip install streamlit pandas scikit-learn

```

**3. Jalankan Aplikasi**
Karena database (`campus.db`) sudah tersedia, kamu bisa langsung menjalankan aplikasi utama dengan Streamlit:

```bash
streamlit run app.py

```

Aplikasi web akan otomatis terbuka di browser kamu pada alamat `http://localhost:8501`.

## 💡 Engineering Note

> **Mengapa Pendekatan Simulated AI?** > Project ini awalnya direncanakan menggunakan LLM API eksternal. Namun, untuk mengoptimalkan biaya pengembangan (*zero-cost prototype*) dan memastikan privasi data, arsitektur diubah menjadi *simulated AI* menggunakan model lokal (*semantic matching*). Ini membuktikan bahwa solusi cerdas dapat dibangun tanpa harus selalu bergantung pada API berbayar.

## 👨‍💻 Author
**desianafw**
* [LinkedIn Profile](https://www.google.com/search?q=https://www.linkedin.com/in/desianafw)
* [GitHub Profile](https://www.google.com/search?q=https://github.com/desianafw)

```

```
