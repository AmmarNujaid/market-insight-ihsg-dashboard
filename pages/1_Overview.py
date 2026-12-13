import streamlit as st
import plotly.express as px
from utils import load_data, apply_custom_css

# ==========================================
# KONFIGURASI DAN STYLE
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

    tahun_list = sorted(df["Tahun"].dropna().unique().tolist())

    tahun_pilihan = st.multiselect(
        "Pilih Tahun",
        options=tahun_list,
        default=tahun_list,
        key="tahun_filter",
        placeholder="Pilih tahun analisis..."
    )

    st.divider()
    st.caption("Sumber: IHSG & JISDOR")

# ==========================================
# FILTER DATA
# ==========================================

filtered = df[df["Tahun"].isin(tahun_pilihan)].copy()
filtered = filtered.sort_values("Date")

if filtered.empty:
    st.warning("Silakan pilih minimal satu tahun pada filter.")
    st.stop()

# ==========================================
# HEADER
# ==========================================

st.title("IHSG & USD/IDR Analytics")

st.caption(
    "Dashboard analisis pergerakan pasar, nilai tukar, "
    "dan volatilitas menggunakan algoritma K-Means."
)

st.divider()

# ==========================================
# MARKET OVERVIEW
# ==========================================

st.subheader("Market Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Observasi",
        f"{len(filtered):,}".replace(",", ".")
    )

with col2:
    st.metric(
        "Rata-rata IHSG",
        f"{filtered['Close'].mean():,.2f}"
    )

with col3:
    st.metric(
        "Rata-rata Kurs",
        f"Rp {filtered['Kurs'].mean():,.0f}"
    )

with col4:
    st.metric(
        "Jumlah Cluster",
        str(filtered["Cluster"].nunique())
    )

# ==========================================
# STYLE GRAFIK
# ==========================================


def style_chart(fig, title, x_title, y_title):

    fig.update_layout(
        title={
            "text": title,
            "font": {
                "size": 19,
                "color": "#FFFFFF",
                "family": "Arial"
            },
            "x": 0.02,
            "xanchor": "left"
        },

        paper_bgcolor="#17263D",
        plot_bgcolor="#101D30",

        font={
            "family": "Arial",
            "size": 13,
            "color": "#F1F5F9"
        },

        xaxis={
            "title": {
                "text": x_title,
                "font": {"size": 14, "color": "#FFFFFF"}
            },
            "tickfont": {"size": 12, "color": "#E2E8F0"},
            "showgrid": True,
            "gridcolor": "#344761",
            "zeroline": False,
            "showline": True,
            "linecolor": "#64748B",
            "automargin": False
        },

        yaxis={
            "title": {
                "text": y_title,
                "font": {"size": 14, "color": "#FFFFFF"}
            },
            "tickfont": {"size": 12, "color": "#E2E8F0"},
            "showgrid": True,
            "gridcolor": "#344761",
            "zeroline": False,
            "showline": True,
            "linecolor": "#64748B",
            "automargin": False
        },

        hoverlabel={
            "bgcolor": "#243750",
            "font": {"color": "#FFFFFF", "size": 13},
            "bordercolor": "#64748B"
        },

        margin={
            "l": 80,
            "r": 25,
            "t": 70,
            "b": 65,
        },

        hovermode="x unified",
        height=480
    )

    return fig

# ==========================================
# PERGERAKAN IHSG
# ==========================================

st.subheader("Pergerakan IHSG")

fig_ihsg = px.line(
    filtered,
    x="Date",
    y="Close"
)

fig_ihsg.update_traces(
    line=dict(
        color="#60A5FA",
        width=2.5
    ),
    hovertemplate=(
        "<b>Tanggal:</b> %{x|%d %B %Y}<br>"
        "<b>IHSG:</b> %{y:,.2f}"
        "<extra></extra>"
    )
)

fig_ihsg = style_chart(
    fig_ihsg,
    "Pergerakan Harga Penutupan IHSG",
    "Tanggal",
    "Indeks IHSG"
)

st.plotly_chart(
    fig_ihsg,
    width="stretch",
    height=480,
    theme=None,
    config={
        "responsive": True,
        "displayModeBar": False
    }
)


# ==========================================
# PERGERAKAN KURS JISDOR
# ==========================================

st.subheader("Pergerakan Nilai Tukar")

fig_kurs = px.line(
    filtered,
    x="Date",
    y="Kurs"
)

fig_kurs.update_traces(
    line=dict(
        color="#34D399",
        width=2.5
    ),
    hovertemplate=(
        "<b>Tanggal:</b> %{x|%d %B %Y}<br>"
        "<b>Kurs:</b> Rp %{y:,.0f}"
        "<extra></extra>"
    )
)

fig_kurs = style_chart(
    fig_kurs,
    "Pergerakan Kurs USD/IDR (JISDOR)",
    "Tanggal",
    "Nilai Tukar (Rupiah)"
)

st.plotly_chart(
    fig_kurs,
    width="stretch",
    height=480,
    theme=None,
    config={
        "responsive": True,
        "displayModeBar": False
    }
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Market Insight | Data Science Project | "
    "Analisis IHSG dan JISDOR 2020–2026"
)
