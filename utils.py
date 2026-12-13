import streamlit as st
import pandas as pd


# ==========================================
# MEMUAT DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv("data/data_analisis.csv")

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    if "Tahun" not in df.columns:
        df["Tahun"] = df["Date"].dt.year

    return df


# ==========================================
# CUSTOM CSS
# ==========================================

def apply_custom_css():

    st.markdown("""
    <style>

    /* =====================================
       PALET WARNA
    ===================================== */

    :root {
        --background: #0B1220;
        --sidebar: #111C30;
        --card: #1B2B43;
        --card-hover: #223752;
        --chart: #142238;
        --border: #344966;

        --text-primary: #F8FAFC;
        --text-secondary: #D5DFEA;
        --text-muted: #A8B7CA;

        --accent-red: #DC3545;
        --accent-red-hover: #B92736;
        --accent-blue: #60A5FA;
    }


    /* =====================================
       BACKGROUND UTAMA
    ===================================== */

    .stApp {
        background-color: var(--background);
        color: var(--text-primary);
    }

    [data-testid="stHeader"] {
        background-color: var(--background);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }


    /* =====================================
       SIDEBAR
    ===================================== */

    [data-testid="stSidebar"] {
        background-color: var(--sidebar);
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--text-secondary);
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--text-primary) !important;
    }


    /* =====================================
       SEMUA TEKS
    ===================================== */

    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary) !important;
        font-weight: 700 !important;
    }

    p, li, label {
        color: var(--text-secondary) !important;
    }

    /* CAPTION DAN TEKS SEKUNDER */
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: #CBD5E1 !important;
        opacity: 1 !important;
    }

    /* TEKS NORMAL */
    .stMarkdown p,
    .stMarkdown li {
        color: #E2E8F0 !important;
    }

    /* LABEL WIDGET */
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p {
        color: #F1F5F9 !important;
    }

    /* =====================================
       PILIHAN TAHUN
       MERAH HANYA PADA TAG
    ===================================== */

    [data-testid="stMultiSelect"] {
        background-color: transparent !important;
    }

    [data-testid="stMultiSelect"] > div > div {
        background-color: #0D1728 !important;
        border: 1px solid #40516B !important;
        border-radius: 10px !important;
    }

    [data-testid="stMultiSelect"] [data-baseweb="tag"] {
        background-color: var(--accent-red) !important;
        border: 1px solid #F05260 !important;
        border-radius: 6px !important;
    }

    [data-testid="stMultiSelect"] [data-baseweb="tag"] * {
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }

    [data-testid="stMultiSelect"] input {
        color: #FFFFFF !important;
    }

    /* Dropdown pilihan tahun */
    [data-baseweb="popover"] {
        background-color: #17243A !important;
    }

    [data-baseweb="menu"] {
        background-color: #17243A !important;
    }

    [role="option"] {
        background-color: #17243A !important;
        color: #F8FAFC !important;
    }

    [role="option"]:hover {
        background-color: #293D59 !important;
    }


    /* =====================================
       METRIC / KARTU STATISTIK
    ===================================== */

    [data-testid="stMetric"] {
        background-color: var(--card) !important;
        border: 1px solid var(--border) !important;
        border-radius: 14px !important;
        padding: 20px 22px !important;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.18);
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] * {
        color: #D5DFEA !important;
        font-size: 14px !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: #FFFFFF !important;
        font-size: 29px !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricDelta"] {
        color: #A8B7CA !important;
    }


    /* =====================================
       GRAFIK
    ===================================== */

    [data-testid="stPlotlyChart"] {
        background-color: var(--chart) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 10px !important;
    }


    /* =====================================
       TABEL
    ===================================== */

    [data-testid="stDataFrame"] {
        background-color: var(--card) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
    }

    [data-testid="stDataFrame"] * {
        color: #E2E8F0 !important;
    }


    /* =====================================
       TOMBOL
    ===================================== */

    .stButton button,
    .stDownloadButton button {
        background-color: var(--accent-red) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 8px 16px !important;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        background-color: var(--accent-red-hover) !important;
        color: #FFFFFF !important;
    }


    /* =====================================
       TABS
    ===================================== */

    [data-baseweb="tab"] {
        color: var(--text-secondary) !important;
    }

    [aria-selected="true"] {
        color: var(--accent-blue) !important;
    }


    /* =====================================
       DIVIDER
    ===================================== */

    hr {
        border-color: var(--border) !important;
    }


    /* =====================================
       ALERT / NOTIFIKASI
    ===================================== */

    [data-testid="stAlert"] {
        border-radius: 10px !important;
    }

    [data-testid="stAlert"] p {
        color: #F8FAFC !important;
    }


    /* =====================================
       SCROLLBAR
    ===================================== */

    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }

    ::-webkit-scrollbar-track {
        background: var(--background);
    }

    ::-webkit-scrollbar-thumb {
        background: #475569;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #64748B;
    }
/* PERBAIKAN LAYOUT GRAFIK */
[data-testid="stPlotlyChart"] {
    width: 100% !important;
    height: auto !important;
    overflow: visible !important;
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    margin: 0 0 20px 0 !important;
}

[data-testid="stPlotlyChart"] > div {
    width: 100% !important;
    overflow: visible !important;
}
    </style>
    """, unsafe_allow_html=True)
