import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ===== Konfigurasi halaman =====
st.set_page_config(
    page_title="Contoh Basic Element Streamlit",
    page_icon="📊",
    layout="wide",
)
sns.set_theme(style="whitegrid")

# ===== Data contoh (dipakai di beberapa bagian) =====
df_karyawan = pd.DataFrame(
    {
        "Nama": ["Andi", "Budi", "Citra", "Dewi", "Eko"],
        "Kota": ["Bandung", "Jakarta", "Bandung", "Surabaya", "Jakarta"],
        "Usia": [22, 24, 25, 23, 28],
        "Gaji (juta)": [5.0, 6.5, 8.0, 7.5, 6.0],
    }
)


# ============================================================
# 1. Basic Element: WRITE
# ============================================================
def contoh_write():
    st.header("1. Basic Element — Write")
    st.markdown(
        "`st.write()` adalah elemen serba guna. Ia otomatis **menebak** cara "
        "terbaik menampilkan objek yang diberikan."
    )
    st.write("Halo, ini sebuah teks!")            # string -> teks
    st.write(3.14)                                 # angka
    st.write([1, 2, 3])                            # list
    st.write({"nama": "Adam", "umur": 30})         # dict -> pasangan kunci-nilai
    st.write("Hasil perkalian:", 10 * 3)           # beberapa argumen sekaligus


# ============================================================
# 2. Basic Element: TEXT
# ============================================================
def contoh_text():
    st.header("2. Basic Element — Text")
    st.markdown(
        "**Tebal**, *miring*, `kode`, dan [tautan](https://www.dicoding.com)"
    )
    st.title("Ini `st.title()`")              # heading paling besar
    st.header("Ini `st.header()`")            # sedang
    st.subheader("Ini `st.subheader()`")      # paling kecil
    st.caption("Ini `st.caption()` — teks kecil berwarna abu-abu.")
    st.code("print('Hello, World!')", language="python")
    st.text("Ini `st.text()` — teks polos rata kiri tanpa format.")
    st.latex(r"e^{i\pi} + 1 = 0")


# ============================================================
# 3. Basic Element: DATA DISPLAY
# ============================================================
def contoh_data_display():
    st.header("3. Basic Element — Data Display")
    st.markdown("Menampilkan data secara cepat dan interaktif.")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**`st.dataframe()`** — tabel interaktif (sort/scroll/zoom):")
        st.dataframe(df_karyawan, use_container_width=True)
    with col2:
        st.markdown("**`st.table()`** — tabel statis:")
        st.table(df_karyawan)

    st.markdown("**`st.metric()`** — angka besar + delta (naik/turun):")
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Gaji", "33 juta", "+2.5 juta")
    m2.metric("Rata-rata Usia", "24.4", "-0.3")
    m3.metric("Jumlah Karyawan", "5", "0")

    st.markdown("**`st.json()`** — menampilkan struktur JSON:")
    st.json({"nama": "Adam", "skill": ["Python", "Machine Learning"]})


# ============================================================
# 4. Basic Element: CHART
# ============================================================
def contoh_chart():
    st.header("4. Basic Element — Chart (st.pyplot)")
    st.markdown("`st.pyplot()` menampilkan figure Matplotlib ke dalam halaman.")

    fig, ax = plt.subplots(figsize=(8, 3))
    x = np.linspace(0, 2 * np.pi, 100)
    ax.plot(x, np.sin(x), label="sin(x)")
    ax.plot(x, np.cos(x), label="cos(x)")
    ax.set_title("Grafik Sinus & Cosinus")
    ax.legend()
    st.pyplot(fig)


# ============================================================
# 5. VISUALISASI PYTHON (Matplotlib & Seaborn) di STREAMLIT
# ============================================================
def contoh_visualisasi():
    st.header("5. Visualisasi Python di dalam Streamlit")
    st.markdown(
        "Grafik dari **Matplotlib** / **Seaborn** ditampilkan langsung lewat `st.pyplot(fig)`."
    )

    # data sintetis untuk contoh visualisasi
    np.random.seed(7)
    n = 300
    vis_df = pd.DataFrame(
        {
            "Kategori": np.random.choice(["A", "B", "C", "D"], n),
            "Nilai": np.random.normal(50, 15, n).round(1),
            "Skor": np.random.randint(0, 100, n),
        }
    )

    # 5.1 Histogram (univariate)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.hist(vis_df["Nilai"], bins=20, color="teal", edgecolor="white")
    ax.set_title("Matplotlib — Histogram: Distribusi Nilai")
    ax.set_xlabel("Nilai")
    ax.set_ylabel("Frekuensi")
    st.pyplot(fig)

    # 5.2 Scatter (bivariate)
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.scatter(vis_df["Nilai"], vis_df["Skor"], alpha=0.5, c="purple")
    ax.set_title("Matplotlib — Scatter: Hubungan Nilai vs Skor")
    ax.set_xlabel("Nilai")
    ax.set_ylabel("Skor")
    st.pyplot(fig)

    # 5.3 Bar chart per kategori
    rata = vis_df.groupby("Kategori")["Nilai"].mean()
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.bar(rata.index, rata.values, color=["red", "green", "blue", "orange"])
    ax.set_title("Matplotlib — Bar Chart: Rata-rata Nilai per Kategori")
    ax.set_xlabel("Kategori")
    ax.set_ylabel("Rata-rata")
    st.pyplot(fig)

    st.markdown("---")

    # 5.4 Seaborn — Boxplot
    st.subheader("Dengan Seaborn")
    fig, ax = plt.subplots(figsize=(8, 3))
    sns.boxplot(data=vis_df, x="Kategori", y="Nilai", ax=ax)
    ax.set_title("Seaborn — Boxplot: Sebaran Nilai per Kategori")
    st.pyplot(fig)

    # 5.5 Seaborn — Violin plot (lebih artistik)
    fig, ax = plt.subplots(figsize=(8, 3))
    sns.violinplot(data=vis_df, x="Kategori", y="Nilai", inner="quart", ax=ax)
    ax.set_title("Seaborn — Violinplot: Bentuk Sebaran")
    st.pyplot(fig)

    # 5.6 Seaborn — Heatmap korelasi
    corr = vis_df.corr(numeric_only=True)
    fig, ax = plt.subplots(figsize=(6, 3))
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Seaborn — Heatmap: Korelasi Antar Variabel")
    st.pyplot(fig)


# ============================================================
# HALAMAN UTAMA
# ============================================================
def main():
    st.title("Contoh Penggunaan Basic Element Streamlit 📊")
    st.markdown(
        "Setiap menu di sidebar memanggil **satu function** yang mendemonstrasikan "
        "satu Basic Element — hasilnya langsung dirender ke halaman ini."
    )

    menu = st.sidebar.radio(
        "Pilih contoh",
        ["Write", "Text", "Data Display", "Chart (pyplot)", "Visualisasi Python"],
    )
    st.sidebar.markdown("---")
    st.sidebar.caption("ILT 5 — Mengembangkan Proyek untuk Analisis Data")

    if menu == "Write":
        contoh_write()
    elif menu == "Text":
        contoh_text()
    elif menu == "Data Display":
        contoh_data_display()
    elif menu == "Chart (pyplot)":
        contoh_chart()
    elif menu == "Visualisasi Python":
        contoh_visualisasi()

    st.markdown("---")
    st.caption("Jalankan dengan: `streamlit run app.py`")


if __name__ == "__main__":
    main()