import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_css

# ==========================================
# KONFIGURASI
# ==========================================

apply_custom_css()
df = load_data()

st.title("Analisis Tren Tahunan")
st.caption(
    "Analisis perubahan volatilitas IHSG dan USD/IDR "
    "serta distribusi cluster berdasarkan tahun."
)

st.divider()

# ==========================================
# FILTER TAHUN
# ==========================================

tahun_list = sorted(df["Tahun"].dropna().unique())

tahun_pilihan = st.multiselect(
    "Pilih Tahun",
    options=tahun_list,
    default=tahun_list,
    key="filter_tahunan"
)

filtered = df[df["Tahun"].isin(tahun_pilihan)].copy()

if filtered.empty:
    st.warning("Pilih minimal satu tahun.")
    st.stop()

# ==========================================
# RINGKASAN TAHUNAN
# ==========================================

st.subheader("Ringkasan Volatilitas Tahunan")

ringkasan = (
    filtered.groupby("Tahun")
    .agg(
        Rata_rata_Volatilitas_IHSG=("Volatilitas_IHSG", "mean"),
        Rata_rata_Volatilitas_Kurs=("Volatilitas_Kurs", "mean"),
        Total_Observasi=("Cluster", "count")
    )
    .reset_index()
)

col1, col2, col3 = st.columns(3)

tahun_tertinggi_ihsg = ringkasan.loc[
    ringkasan["Rata_rata_Volatilitas_IHSG"].idxmax()
]

tahun_terendah_ihsg = ringkasan.loc[
    ringkasan["Rata_rata_Volatilitas_IHSG"].idxmin()
]

col1.metric(
    "Volatilitas IHSG Tertinggi",
    f"{tahun_tertinggi_ihsg['Rata_rata_Volatilitas_IHSG']:.4f}",
    f"Tahun {int(tahun_tertinggi_ihsg['Tahun'])}"
)

col2.metric(
    "Volatilitas IHSG Terendah",
    f"{tahun_terendah_ihsg['Rata_rata_Volatilitas_IHSG']:.4f}",
    f"Tahun {int(tahun_terendah_ihsg['Tahun'])}"
)

col3.metric(
    "Total Observasi",
    f"{len(filtered):,}".replace(",", ".")
)

st.divider()

# ==========================================
# GRAFIK VOLATILITAS TAHUNAN
# ==========================================

st.subheader("Perbandingan Volatilitas IHSG dan Kurs")

volatilitas_long = ringkasan.melt(
    id_vars="Tahun",
    value_vars=[
        "Rata_rata_Volatilitas_IHSG",
        "Rata_rata_Volatilitas_Kurs"
    ],
    var_name="Variabel",
    value_name="Rata-rata Volatilitas"
)

volatilitas_long["Variabel"] = volatilitas_long[
    "Variabel"
].replace({
    "Rata_rata_Volatilitas_IHSG": "Volatilitas IHSG",
    "Rata_rata_Volatilitas_Kurs": "Volatilitas Kurs"
})

fig_vol = px.line(
    volatilitas_long,
    x="Tahun",
    y="Rata-rata Volatilitas",
    color="Variabel",
    markers=True,
    color_discrete_map={
        "Volatilitas IHSG": "#60A5FA",
        "Volatilitas Kurs": "#34D399"
    }
)

fig_vol.update_layout(
    title="Tren Rata-rata Volatilitas per Tahun",
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(color="#E2E8F0"),
    xaxis_title="Tahun",
    yaxis_title="Rata-rata Volatilitas",
    hovermode="x unified",
    margin=dict(l=60, r=30, t=70, b=60),
    legend_title="Variabel"
)

st.plotly_chart(fig_vol, width="stretch", theme=None)

st.divider()

# ==========================================
# DISTRIBUSI CLUSTER PER TAHUN
# ==========================================

st.subheader("Distribusi Cluster Berdasarkan Tahun")

distribusi = (
    filtered.groupby(["Tahun", "Cluster"])
    .size()
    .reset_index(name="Jumlah Observasi")
)

fig_cluster = px.bar(
    distribusi,
    x="Tahun",
    y="Jumlah Observasi",
    color="Cluster",
    barmode="group",
    text="Jumlah Observasi",
    color_discrete_map={
        0: "#60A5FA",
        1: "#F59E0B"
    }
)

fig_cluster.update_layout(
    title="Jumlah Observasi Setiap Cluster per Tahun",
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(color="#E2E8F0"),
    xaxis_title="Tahun",
    yaxis_title="Jumlah Observasi",
    margin=dict(l=60, r=30, t=70, b=60),
    legend_title="Cluster"
)

st.plotly_chart(fig_cluster, width="stretch", theme=None)

st.divider()

# ==========================================
# PERSENTASE CLUSTER PER TAHUN
# ==========================================

st.subheader("Persentase Cluster per Tahun")

persentase = (
    distribusi.assign(
        Persentase=lambda x:
        x["Jumlah Observasi"] /
        x.groupby("Tahun")["Jumlah Observasi"].transform("sum") * 100
    )
)

fig_persen = px.bar(
    persentase,
    x="Tahun",
    y="Persentase",
    color="Cluster",
    barmode="stack",
    text=persentase["Persentase"].map(
        lambda x: f"{x:.1f}%"
    ),
    color_discrete_map={
        0: "#60A5FA",
        1: "#F59E0B"
    }
)

fig_persen.update_layout(
    title="Proporsi Cluster 0 dan Cluster 1 per Tahun",
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(color="#E2E8F0"),
    xaxis_title="Tahun",
    yaxis_title="Persentase (%)",
    yaxis=dict(range=[0, 100]),
    margin=dict(l=60, r=30, t=70, b=60),
    legend_title="Cluster"
)

st.plotly_chart(fig_persen, width="stretch", theme=None)

st.divider()

# ==========================================
# TABEL RINGKASAN
# ==========================================

st.subheader("Tabel Ringkasan Tahunan")

tabel = ringkasan.rename(columns={
    "Rata_rata_Volatilitas_IHSG": "Volatilitas IHSG",
    "Rata_rata_Volatilitas_Kurs": "Volatilitas Kurs",
    "Total_Observasi": "Total Observasi"
})

st.dataframe(
    tabel.round(4),
    hide_index=True,
    width="stretch"
)

st.divider()

# ==========================================
# INTERPRETASI HASIL
# ==========================================

st.subheader("Interpretasi Hasil")

tahun_awal = int(ringkasan["Tahun"].min())
tahun_akhir = int(ringkasan["Tahun"].max())

st.markdown(f"""
Analisis tren tahunan dilakukan untuk melihat perubahan
karakteristik volatilitas IHSG dan nilai tukar USD/IDR
selama periode **{tahun_awal}–{tahun_akhir}**.

### 1. Perubahan Volatilitas IHSG

Berdasarkan data tahun yang dipilih, rata-rata volatilitas IHSG
tertinggi terdapat pada tahun **{int(tahun_tertinggi_ihsg['Tahun'])}**,
yaitu sebesar **{tahun_tertinggi_ihsg['Rata_rata_Volatilitas_IHSG']:.4f}**.

Sementara itu, rata-rata volatilitas terendah terdapat pada tahun
**{int(tahun_terendah_ihsg['Tahun'])}**, yaitu sebesar
**{tahun_terendah_ihsg['Rata_rata_Volatilitas_IHSG']:.4f}**.

Hal ini menunjukkan bahwa tingkat fluktuasi IHSG tidak selalu sama
setiap tahun dan mengalami perubahan selama periode pengamatan.

### 2. Perubahan Volatilitas Nilai Tukar

Grafik volatilitas kurs menunjukkan perubahan tingkat fluktuasi
nilai tukar USD/IDR dari tahun ke tahun.

Perbandingan ini membantu melihat apakah perubahan nilai tukar
memiliki pola volatilitas tahunan yang serupa atau berbeda
dengan pergerakan IHSG.

### 3. Distribusi Cluster

Distribusi cluster memperlihatkan jumlah observasi yang termasuk
ke dalam Cluster 0 dan Cluster 1 pada setiap tahun.

Cluster 0 merepresentasikan kelompok dengan volatilitas relatif
lebih rendah, sedangkan Cluster 1 merepresentasikan kelompok
dengan volatilitas relatif lebih tinggi.

Perubahan jumlah observasi Cluster 1 dapat digunakan untuk
mengidentifikasi tahun-tahun ketika kondisi dengan fluktuasi
relatif tinggi lebih sering ditemukan.

### 4. Kesimpulan

Secara keseluruhan, analisis tahunan memberikan gambaran mengenai
perubahan volatilitas IHSG dan USD/IDR serta distribusi karakteristik
pasar berdasarkan hasil pengelompokan K-Means.

Hasil ini bersifat deskriptif dan tidak dapat digunakan untuk
menyimpulkan hubungan sebab-akibat antara nilai tukar dan IHSG.
""")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Market Insight | Data Science Project | "
    "Analisis IHSG dan JISDOR 2020–2026"
)
