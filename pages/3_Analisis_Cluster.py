import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, apply_custom_css

# ==========================================
# KONFIGURASI
# ==========================================

apply_custom_css()
df = load_data()

st.title("Analisis Cluster")
st.caption(
    "Pengelompokan kondisi pasar berdasarkan return "
    "dan volatilitas IHSG serta USD/IDR menggunakan K-Means."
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
    key="cluster_tahun_filter"
)

filtered = df[df["Tahun"].isin(tahun_pilihan)].copy()

if filtered.empty:
    st.warning("Pilih minimal satu tahun.")
    st.stop()

# ==========================================
# RINGKASAN CLUSTER
# ==========================================

st.subheader("Ringkasan Cluster")

cluster_count = filtered["Cluster"].value_counts().sort_index()

col1, col2, col3 = st.columns(3)

col1.metric("Total Observasi", f"{len(filtered):,}".replace(",", "."))
col2.metric("Jumlah Cluster", filtered["Cluster"].nunique())
col3.metric("Cluster Terbesar", f"Cluster {cluster_count.idxmax()}")

# ==========================================
# DISTRIBUSI CLUSTER
# ==========================================

st.subheader("Distribusi Data Cluster")

distribusi = (
    filtered["Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

distribusi.columns = ["Cluster", "Jumlah Data"]

fig_dist = px.bar(
    distribusi,
    x="Cluster",
    y="Jumlah Data",
    text="Jumlah Data",
    color="Cluster",
    color_discrete_sequence=["#60A5FA", "#F87171"]
)

fig_dist.update_layout(
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(color="#F8FAFC"),
    xaxis_title="Cluster",
    yaxis_title="Jumlah Observasi",
    showlegend=False
)

fig_dist.update_traces(
    textposition="outside",
    textfont=dict(color="#FFFFFF")
)

st.plotly_chart(fig_dist, use_container_width=True, theme=None)

# ==========================================
# KARAKTERISTIK CLUSTER
# ==========================================

st.subheader("Karakteristik Masing-masing Cluster")

kolom_fitur = [
    "Return_IHSG",
    "Return_Kurs",
    "Volatilitas_IHSG",
    "Volatilitas_Kurs"
]

karakteristik = (
    filtered.groupby("Cluster")[kolom_fitur]
    .mean()
    .reset_index()
)

st.dataframe(
    karakteristik.round(4),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# VISUALISASI PERSEBARAN CLUSTER
# ==========================================

st.subheader("Visualisasi Persebaran Cluster")

fig_scatter = px.scatter(
    filtered,
    x="Volatilitas_IHSG",
    y="Volatilitas_Kurs",
    color="Cluster",
    color_discrete_sequence=["#60A5FA", "#F87171"],
    hover_data=["Date", "Return_IHSG", "Return_Kurs"],
    opacity=0.7
)

fig_scatter.update_layout(
    title=dict(
        text="Persebaran Cluster Berdasarkan Volatilitas",
        font=dict(size=18, color="#F8FAFC")
    ),
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(color="#E2E8F0"),
    xaxis_title="Volatilitas IHSG",
    yaxis_title="Volatilitas Kurs",
    legend_title="Cluster"
)

st.plotly_chart(fig_scatter, use_container_width=True, theme=None)


# ==========================================
# INTERPRETASI HASIL CLUSTER
# ==========================================

st.subheader("Interpretasi Hasil")

# Menghitung jumlah dan persentase observasi
jumlah_cluster = filtered["Cluster"].value_counts().sort_index()
total_observasi = len(filtered)

persentase_cluster = (
    jumlah_cluster / total_observasi * 100
)

# Mengambil karakteristik rata-rata setiap cluster
karakteristik = filtered.groupby("Cluster")[
    [
        "Return_IHSG",
        "Return_Kurs",
        "Volatilitas_IHSG",
        "Volatilitas_Kurs"
    ]
].mean()

# Interpretasi Cluster 0
jumlah_c0 = jumlah_cluster.get(0, 0)
persen_c0 = persentase_cluster.get(0, 0)

# Interpretasi Cluster 1
jumlah_c1 = jumlah_cluster.get(1, 0)
persen_c1 = persentase_cluster.get(1, 0)

if 0 in karakteristik.index and 1 in karakteristik.index:
    vol_ihsg_c0 = karakteristik.loc[0, "Volatilitas_IHSG"]
    vol_ihsg_c1 = karakteristik.loc[1, "Volatilitas_IHSG"]

    vol_kurs_c0 = karakteristik.loc[0, "Volatilitas_Kurs"]
    vol_kurs_c1 = karakteristik.loc[1, "Volatilitas_Kurs"]

    st.markdown("### 1. Karakteristik Cluster 0")

    st.markdown(f"""
    Cluster 0 merupakan kelompok dengan jumlah observasi terbesar,
    yaitu **{jumlah_c0:,} observasi ({persen_c0:.2f}%)** dari seluruh
    data yang dianalisis.

    Berdasarkan nilai rata-ratanya, cluster ini memiliki volatilitas
    IHSG sebesar **{vol_ihsg_c0:.4f}** dan volatilitas kurs sebesar
    **{vol_kurs_c0:.4f}**.

    Nilai tersebut menunjukkan bahwa Cluster 0 memiliki tingkat
    fluktuasi yang relatif lebih rendah dibandingkan Cluster 1.
    Dengan demikian, kelompok ini dapat menggambarkan kondisi
    pergerakan pasar yang relatif lebih stabil selama periode
    pengamatan.
    """)

    st.divider()

    st.markdown("### 2. Karakteristik Cluster 1")

    st.markdown(f"""
    Cluster 1 terdiri dari **{jumlah_c1:,} observasi ({persen_c1:.2f}%)**.
    Jumlah ini jauh lebih sedikit dibandingkan Cluster 0.

    Meskipun jumlah observasinya lebih kecil, Cluster 1 memiliki
    rata-rata volatilitas IHSG sebesar **{vol_ihsg_c1:.4f}** dan
    volatilitas kurs sebesar **{vol_kurs_c1:.4f}**.

    Kedua nilai tersebut lebih tinggi dibandingkan Cluster 0.
    Hal ini menunjukkan bahwa Cluster 1 memiliki karakteristik
    pergerakan IHSG dan nilai tukar yang relatif lebih berfluktuasi.

    Cluster ini dapat menggambarkan periode ketika perubahan kondisi
    pasar dan nilai tukar cenderung lebih besar dibandingkan kondisi
    pada Cluster 0.
    """)

    st.divider()

    st.markdown("### 3. Perbandingan Kedua Cluster")

    st.markdown(f"""
    Berdasarkan hasil pengelompokan menggunakan algoritma K-Means,
    terdapat perbedaan karakteristik yang cukup jelas antara kedua
    cluster.

    - **Cluster 0** mendominasi data dengan proporsi {persen_c0:.2f}%,
      serta memiliki tingkat volatilitas IHSG dan kurs yang relatif
      lebih rendah.
    - **Cluster 1** mencakup {persen_c1:.2f}% observasi, tetapi memiliki
      tingkat volatilitas yang lebih tinggi pada kedua variabel.

    Perbedaan tersebut menunjukkan bahwa data pergerakan IHSG dan
    USD/IDR selama periode pengamatan dapat dikelompokkan menjadi
    dua karakteristik utama, yaitu kondisi dengan fluktuasi relatif
    rendah dan kondisi dengan fluktuasi relatif tinggi.
    """)

    st.divider()

    st.markdown("### 4. Kesimpulan Analisis")

    st.markdown("""
    Hasil clustering memperlihatkan bahwa algoritma K-Means mampu
    mengelompokkan observasi berdasarkan karakteristik return dan
    volatilitas IHSG serta USD/IDR.

    Cluster 0 merepresentasikan kelompok dengan volatilitas relatif
    lebih rendah, sedangkan Cluster 1 merepresentasikan kelompok
    dengan volatilitas relatif lebih tinggi.

    Hasil ini bersifat deskriptif untuk menggambarkan pola pergerakan
    pasar selama periode 2020–2026. Pengelompokan tidak dapat
    digunakan untuk menyimpulkan bahwa perubahan nilai tukar
    menyebabkan perubahan IHSG, maupun sebaliknya.
    """)

else:
    st.info("Interpretasi membutuhkan data Cluster 0 dan Cluster 1.")
