# asah-ilt-05 — Mengembangkan Proyek untuk Analisis Data

Materi praktik **ILT 5 ASAH** bertema *Mengembangkan Proyek untuk Analisis Data*. Repositori ini berisi dua bagian yang saling melengkapi: sebuah **notebook** untuk mengenal library analisis data di Python, dan sebuah **dashboard Streamlit** untuk mempraktikkan visualisasi data secara interaktif.

## Isi Proyek

### 1. Notebook — `Contoh_Penggunaan_Library_Data_Analisis.ipynb`

Fokus pada pengenalan **library analisis data** di Python. Notebook ini membahas satu per satu library yang umum dipakai seorang analis data, lengkap dengan contoh kode kecil yang langsung bisa dijalankan:

- **NumPy** 🧮 — array (ndarray), operasi vektor tanpa loop, dan statistik dasar (mean, median, standar deviasi).
- **Pandas** 🐼 — DataFrame & Series, inspeksi awal data (*assessing*), data wrangling (cleaning, filtering, sorting), *grouping*, serta membaca/menulis file.
- **SciPy** 🔬 — komputasi saintifik dan uji statistik (uji-t, distribusi normal, korelasi).
- **Matplotlib** 📊 — visualisasi dasar: line plot, bar chart, scatter plot, dan histogram.
- **Seaborn** 🌊 — visualisasi statistik yang atraktif: histogram, boxplot, heatmap korelasi, hingga plot yang lebih artistik.
- **Exploratory vs Explanatory Analysis** 🔍📢 — perbedaan dua tujuan analisis: *exploratory* (mengeksplorasi & memahami data lewat banyak grafik cepat) dan *explanatory* (membagikan wawasan lewat satu visualisasi yang dipoles untuk audiens).

### 2. Dashboard — `app.py`

Fokus pada **pembuatan dashboard dan visualisasi data** menggunakan **Streamlit**. Aplikasi ini mendemonstrasikan *basic element* Streamlit, di mana setiap menu di sidebar memanggil satu fungsi yang menampilkan satu elemen:

- **Write** — `st.write()` yang otomatis menampilkan berbagai tipe objek.
- **Text** — elemen teks seperti `title`, `header`, `subheader`, `caption`, `code`, dan `latex`.
- **Data Display** — menampilkan data dengan `dataframe`, `table`, `metric`, dan `json`.
- **Chart (pyplot)** — menampilkan figure Matplotlib dengan `st.pyplot()`.
- **Visualisasi Python** — menampilkan grafik Matplotlib & Seaborn (histogram, scatter, bar chart, boxplot, violin plot, heatmap korelasi) langsung di dalam aplikasi web.

## Instalasi

Pastikan **Python 3.10+** sudah terpasang.

1. Clone repositori ini dan masuk ke foldernya:

   ```bash
   git clone https://github.com/adammb86/asah-ilt-05.git
   cd asah-ilt-05
   ```

2. (Disarankan) buat dan aktifkan virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS / Linux
   venv\Scripts\activate         # Windows
   ```

3. Pasang seluruh dependensi:

   ```bash
   pip install -r requirements.txt
   ```

## Cara Menjalankan

### Menjalankan Notebook

```bash
jupyter notebook Contoh_Penggunaan_Library_Data_Analisis.ipynb
```

Atau buka melalui **JupyterLab** / **VS Code**, lalu jalankan sel dari atas ke bawah.

### Menjalankan Dashboard Streamlit

```bash
streamlit run app.py
```

Aplikasi akan terbuka otomatis di browser (biasanya di `http://localhost:8501`). Gunakan menu di sidebar untuk berpindah antar contoh elemen.

## Struktur Berkas

```
asah-ilt-05/
├── Contoh_Penggunaan_Library_Data_Analisis.ipynb   # Notebook: pengenalan library analisis data
├── app.py                                          # Dashboard Streamlit: elemen & visualisasi data
├── contoh_data.csv                                 # Data contoh untuk latihan
├── requirements.txt                                # Daftar dependensi
└── README.md
```
