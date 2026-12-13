# IHSG & USD/IDR Analytics Dashboard

Dashboard interaktif untuk menganalisis pergerakan Indeks Harga Saham Gabungan (IHSG) dan nilai tukar Rupiah terhadap Dolar AS (USD/IDR atau JISDOR) selama periode 2020–2026.

Proyek ini dibuat sebagai bagian dari Project Data Science dengan menggunakan analisis korelasi dan algoritma K-Means Clustering.

## Fitur Dashboard

1. **Overview**
   - Ringkasan data IHSG dan USD/IDR.
   - Grafik pergerakan harga penutupan IHSG.
   - Ringkasan indikator pasar.

2. **Analisis Korelasi**
   - Analisis korelasi Pearson.
   - Analisis korelasi Spearman.
   - Scatter plot hubungan return IHSG dan perubahan nilai tukar USD/IDR.
   - Interpretasi hasil korelasi.

3. **Analisis Cluster**
   - Pengelompokan data menggunakan algoritma K-Means.
   - Visualisasi distribusi cluster.
   - Karakteristik masing-masing cluster.
   - Interpretasi kondisi volatilitas pasar.

4. **Analisis Tahunan**
   - Perbandingan volatilitas IHSG dan USD/IDR setiap tahun.
   - Distribusi dan persentase cluster berdasarkan tahun.
   - Tabel ringkasan hasil analisis tahunan.

## Metode yang Digunakan

- Data Cleaning dan Data Integration
- Feature Engineering
- Pearson Correlation
- Spearman Correlation
- StandardScaler
- Elbow Method
- Silhouette Score
- K-Means Clustering

## Teknologi

- Python
- Streamlit
- Pandas
- Plotly

## Struktur Folder

```text
dashboard-ihsg/
│
├── app.py
├── utils.py
├── requirements.txt
├── README.md
│
├── data/
│   └── data_analisis.csv
│
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Korelasi.py
│   ├── 3_Analisis_Cluster.py
│   └── 4_Analisis_Tahunan.py
│
├── assets/
│
└── .streamlit/
    └── config.toml
```

## Instalasi dan Menjalankan Dashboard

### 1. Clone Repository

```bash
git clone URL_REPOSITORY
```

### 2. Masuk ke Folder Proyek

```bash
cd dashboard-ihsg
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Jalankan Dashboard

```bash
python -m streamlit run app.py
```

Dashboard akan terbuka melalui browser pada alamat lokal yang ditampilkan oleh Streamlit.

## Dataset

Dataset yang digunakan mencakup data IHSG dan nilai tukar USD/IDR (JISDOR) pada periode 2020–2026.

Sumber dataset:
- Data IHSG: cantumkan tautan sumber dataset IHSG yang digunakan.
- Data JISDOR: Bank Indonesia.

Data yang telah melalui proses pengolahan dan analisis disimpan dalam folder `data/`.

## Catatan

Hasil analisis bersifat deskriptif dan digunakan untuk memahami hubungan statistik serta pola volatilitas data. Hasil korelasi tidak menunjukkan hubungan sebab-akibat dan dashboard ini bukan alat rekomendasi investasi.