import streamlit as st
import pandas as pd
import plotly.express as px

from menu import mostrar_menu

mostrar_menu()

st.set_page_config(
    page_title="Visão Geral",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    max-width: 95%;
    padding-top: 3rem;
}
</style>
""", unsafe_allow_html=True)

df = pd.read_csv("kepler_observations_final_v2.csv")

st.title("✦ Visão Geral")

total = len(df)
confirmados = len(df[df["koi_disposition"] == "CONFIRMED"])
candidatos = len(df[df["koi_disposition"] == "CANDIDATE"])
nao_classificados = len(df[df["koi_disposition"] == "NOT DISPOSITIONED"])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Observações", total)
col2.metric("Confirmados", confirmados)
col3.metric("Candidatos", candidatos)
col4.metric("Não classificados", nao_classificados)

st.markdown("---")

ordem_status = [
    "CONFIRMED",
    "CANDIDATE",
    "NOT DISPOSITIONED",
    "FALSE POSITIVE"
]

nomes_status = {
    "CONFIRMED": "Confirmados",
    "CANDIDATE": "Candidatos",
    "NOT DISPOSITIONED": "Não classificados",
    "FALSE POSITIVE": "Falsos positivos"
}

status = df["koi_disposition"].value_counts().reindex(ordem_status).reset_index()
status.columns = ["status", "quantidade"]
status["status_pt"] = status["status"].map(nomes_status)
status["porcentagem"] = (status["quantidade"] / total * 100).round(2)

st.markdown("""
<p style="
    font-size: 18px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 25px;
    margin-bottom: 35px;
">
Os gráficos mostram a distribuição das observações realizadas pelo telescópio espacial Kepler.
A maior parte dos registros corresponde a exoplanetas confirmados, enquanto candidatos e objetos ainda não classificados representam observações que exigem análises adicionais.
</p>
""", unsafe_allow_html=True)

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("Status das observações Kepler")

    fig_status = px.bar(
        status,
        x="status_pt",
        y="quantidade",
        text="quantidade",
        labels={
            "status_pt": "Classificação",
            "quantidade": "Quantidade"
        },
        template="plotly_dark"
    )

    fig_status.update_traces(
        textposition="outside"
    )

    fig_status.update_layout(
        height=450,
        showlegend=False,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="",
        yaxis_title="Quantidade de observações"
    )

    st.plotly_chart(fig_status, use_container_width=True)

with col_graf2:
    st.subheader("Distribuição percentual")

    fig_pizza = px.pie(
        status,
        names="status_pt",
        values="quantidade",
        hole=0.45,
        template="plotly_dark"
    )

    fig_pizza.update_traces(
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>Quantidade: %{value}<br>Percentual: %{percent}<extra></extra>"
    )

    fig_pizza.update_layout(
        height=450,
        margin=dict(l=20, r=20, t=40, b=20),
        legend_title_text="Classificação"
    )

    st.plotly_chart(fig_pizza, use_container_width=True)


st.markdown("---")

with st.expander("Ver amostra do dataset"):
    st.dataframe(df.head(10), use_container_width=True)