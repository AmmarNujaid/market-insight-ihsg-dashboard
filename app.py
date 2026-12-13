import streamlit as st

# Konfigurasi aplikasi
st.set_page_config(
    page_title="Market Insight | IHSG & USD/IDR",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Daftar halaman
overview = st.Page(
    "pages/1_Overview.py",
    title="Overview",
    icon="📊",
    default=True
)

korelasi = st.Page(
    "pages/2_Korelasi.py",
    title="Analisis Korelasi",
    icon="📉"
)

cluster = st.Page(
    "pages/3_Analisis_Cluster.py",
    title="Analisis Cluster",
    icon="🎯"
)

tahunan = st.Page(
    "pages/4_Analisis_Tahunan.py",
    title="Analisis Tahunan",
    icon="📅"
)

# Navigasi
navigation = st.navigation([
    overview,
    korelasi,
    cluster,
    tahunan
])

navigation.run()
