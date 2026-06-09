import streamlit as st

st.set_page_config(
    page_title="Dashboard Kepler",
    page_icon="˙⋆✮",
    layout="wide"
)

# Sidebar personalizada
st.sidebar.page_link("app.py", label=" Início")
st.sidebar.page_link("pages/1_visao_geral.py", label="✦ Visão Geral")
st.sidebar.page_link("pages/2_planetas.py", label="⊹ Planetas")
st.sidebar.page_link("pages/3_estrelas.py", label="★ Estrelas")
st.sidebar.page_link("pages/4_relacoes.py", label="✧ Relações")
st.sidebar.page_link("pages/5_conclusoes.py", label="✺ Conclusões")

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 20% 20%, rgba(255,255,255,0.9) 1px, transparent 2px),
        radial-gradient(circle at 80% 30%, rgba(255,255,255,0.7) 1px, transparent 2px),
        radial-gradient(circle at 40% 70%, rgba(255,255,255,0.8) 1px, transparent 2px),
        radial-gradient(circle at 65% 85%, rgba(255,255,255,0.6) 1px, transparent 2px),
        radial-gradient(circle at top, #1b2735 0%, #090a0f 65%);
    background-size:
        180px 180px,
        260px 260px,
        340px 340px,
        420px 420px,
        100% 100%;
}

a {
    text-decoration: none;
}

.titulo {
    text-align: center;
    font-size: 64px;
    font-weight: 800;
    color: white;
    margin-top: 90px;
}

.subtitulo {
    text-align: center;
    font-size: 22px;
    color: #d6ddff;
    margin-top: 10px;
    margin-bottom: 45px;
}

.card {
    background-color: rgba(255, 255, 255, 0.08);
    padding: 28px;
    border-radius: 18px;
    text-align: center;
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.18);
    min-height: 145px;
    backdrop-filter: blur(6px);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-6px);
    background-color: rgba(255, 255, 255, 0.13);
    border: 1px solid rgba(255, 223, 120, 0.45);
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="titulo">˙⋆✮ Dashboard Kepler</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitulo">Análise exploratória de exoplanetas observados pelo telescópio espacial Kepler</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <a href="/planetas" target="_self">
            <div class="card">
                <h3>⊹ Exoplanetas</h3>
                <p>Análise de planetas fora do Sistema Solar.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <a href="/estrelas" target="_self">
            <div class="card">
                <h3>★ Estrelas </h3>
                <p>Exploração das características das estrelas hospedeiras.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <a href="/relacoes" target="_self">
            <div class="card">
                <h3>✧ Relações </h3>
                <p>Visualização de padrões entre planetas e estrelas.</p>
            </div>
        </a>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

st.info("Use o menu lateral para navegar entre as seções do dashboard.")

st.markdown("""
<br>

<div style='text-align:center; color:#8a8fa3; font-size:14px;'>
Fonte dos dados: NASA Exoplanet Archive • Missão Kepler
</div>
""", unsafe_allow_html=True)