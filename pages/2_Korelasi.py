import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import pearsonr, spearmanr
from utils import load_data, apply_custom_css

# ==========================================
# KONFIGURASI
# ==========================================

apply_custom_css()
df = load_data()

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.title("📈 MARKET INSIGHT")
    st.caption("IHSG & USD/IDR Analytics")
    st.divider()

    tahun_list = sorted(df["Tahun"].dropna().unique())

    tahun_pilihan = st.multiselect(
        "Pilih Tahun",
        options=tahun_list,
        default=tahun_list,
        key="tahun_korelasi"
    )

    st.divider()
    st.caption("Sumber: IHSG & JISDOR")

# ==========================================
# FILTER DATA
# ==========================================

filtered = df[df["Tahun"].isin(tahun_pilihan)].copy()

filtered = filtered.dropna(
    subset=["Return_IHSG", "Return_Kurs"]
)

if filtered.empty or len(filtered) < 2:
    st.warning("Data tidak cukup untuk menghitung korelasi.")
    st.stop()

# ==========================================
# PERHITUNGAN KORELASI
# ==========================================

pearson_corr, pearson_p = pearsonr(
    filtered["Return_IHSG"],
    filtered["Return_Kurs"]
)

spearman_corr, spearman_p = spearmanr(
    filtered["Return_IHSG"],
    filtered["Return_Kurs"]
)

# ==========================================
# HEADER
# ==========================================

st.title("Analisis Korelasi")
st.caption(
    "Analisis hubungan pergerakan return IHSG "
    "dengan perubahan nilai tukar USD/IDR (JISDOR)."
)

st.divider()

# ==========================================
# RINGKASAN
# ==========================================

st.subheader("Ringkasan Korelasi")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Korelasi Pearson",
    f"{pearson_corr:.4f}"
)

col2.metric(
    "Korelasi Spearman",
    f"{spearman_corr:.4f}"
)

col3.metric(
    "Total Observasi",
    f"{len(filtered):,}".replace(",", ".")
)

# ==========================================
# INTERPRETASI
# ==========================================

def interpretasi_korelasi(nilai):

    kekuatan = abs(nilai)

    if kekuatan < 0.20:
        tingkat = "sangat lemah"
    elif kekuatan < 0.40:
        tingkat = "lemah"
    elif kekuatan < 0.60:
        tingkat = "sedang"
    elif kekuatan < 0.80:
        tingkat = "kuat"
    else:
        tingkat = "sangat kuat"

    if nilai > 0:
        arah = "positif"
    elif nilai < 0:
        arah = "negatif"
    else:
        arah = "tidak memiliki arah hubungan"

    return tingkat, arah


tingkat, arah = interpretasi_korelasi(pearson_corr)

st.subheader("Interpretasi Hasil")

st.info(
    f"Berdasarkan metode Pearson, diperoleh nilai korelasi "
    f"{pearson_corr:.4f}. Nilai tersebut menunjukkan hubungan "
    f"{arah} dengan tingkat kekuatan {tingkat} antara "
    f"return IHSG dan perubahan nilai tukar USD/IDR."
)

st.write(
    f"Nilai signifikansi Pearson (p-value): "
    f"**{pearson_p:.4e}**"
)

st.write(
    f"Nilai signifikansi Spearman (p-value): "
    f"**{spearman_p:.4e}**"
)

st.caption(
    "Catatan: Korelasi menunjukkan hubungan statistik, "
    "bukan hubungan sebab-akibat."
)

st.divider()

# ==========================================
# SCATTER PLOT
# ==========================================

st.subheader("Hubungan Return IHSG dan Return Kurs")

fig = px.scatter(
    filtered,
    x="Return_Kurs",
    y="Return_IHSG",
    trendline="ols",
    opacity=0.55
)

fig.update_traces(
    marker=dict(
        color="#60A5FA",
        size=6
    ),
    selector=dict(mode="markers")
)

fig.update_layout(
    title=dict(
        text="Scatter Plot Return IHSG dan Return Kurs",
        font=dict(size=19, color="#F8FAFC"),
        x=0.02
    ),
    paper_bgcolor="#142238",
    plot_bgcolor="#101D31",
    font=dict(
        family="Arial",
        size=13,
        color="#E2E8F0"
    ),
    xaxis=dict(
        title="Return Kurs (%)",
        gridcolor="#2B3D56",
        tickfont=dict(color="#E2E8F0"),
        zeroline=True,
        zerolinecolor="#64748B"
    ),
    yaxis=dict(
        title="Return IHSG (%)",
        gridcolor="#2B3D56",
        tickfont=dict(color="#E2E8F0"),
        zeroline=True,
        zerolinecolor="#64748B"
    ),
    hoverlabel=dict(
        bgcolor="#243750",
        font=dict(color="#FFFFFF")
    ),
    margin=dict(l=80, r=30, t=75, b=70)
)

st.plotly_chart(
    fig,
    width="stretch",
    height=500,
    theme=None,
    config={"responsive": True, "displayModeBar": False}
)

# ==========================================
# PERBANDINGAN METODE
# ==========================================

st.divider()
st.subheader("Perbandingan Metode Korelasi")

hasil_korelasi = pd.DataFrame({
    "Metode": ["Pearson", "Spearman"],
    "Koefisien Korelasi": [
        pearson_corr,
        spearman_corr
    ],
    "P-value": [
        pearson_p,
        spearman_p
    ]
})

st.dataframe(
    hasil_korelasi,
    width="stretch",
    hide_index=True,
    column_config={
        "Koefisien Korelasi": st.column_config.NumberColumn(
            format="%.4f"
        ),
        "P-value": st.column_config.NumberColumn(
            format="%.4e"
        )
    }
)

st.caption(
    "Pearson mengukur hubungan linear, sedangkan Spearman "
    "mengukur hubungan monotonik berdasarkan peringkat data."
)

st.divider()

st.caption(
    "Market Insight | Data Science Project | "
    "Analisis IHSG dan JISDOR 2020–2026"
)