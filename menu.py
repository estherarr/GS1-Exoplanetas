import streamlit as st

def mostrar_menu():
    st.sidebar.page_link("app.py", label=" Início")
    st.sidebar.page_link("pages/1_visao_geral.py", label="✦ Visão Geral")
    st.sidebar.page_link("pages/2_planetas.py", label="⊹ Planetas")
    st.sidebar.page_link("pages/3_estrelas.py", label="★ Estrelas")
    st.sidebar.page_link("pages/4_relacoes.py", label="✧ Relações")
    st.sidebar.page_link("pages/5_conclusoes.py", label="Conclusões")
    st.sidebar.page_link("pages/6_simulador_ia.py", label="✹ Simulador IA")