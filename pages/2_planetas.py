import streamlit as st
import pandas as pd
import plotly.express as px

from menu import mostrar_menu

mostrar_menu()



st.set_page_config(
    page_title="Planetas",
    page_icon="⊹",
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

st.title("⊹ Planetas")

st.markdown("""
<p style="
    font-size: 18px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 25px;
    margin-bottom: 35px;
">
Esta seção explora características dos exoplanetas observados pelo telescópio espacial Kepler, como temperatura,
raio e período orbital. Esses dados ajudam a compreender a diversidade de mundos encontrados
fora do Sistema Solar.
</p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

col1.metric("Temperatura mediana", f"{df['koi_teq'].median():.0f} K")
col2.metric("Raio mediano", f"{df['koi_prad'].median():.2f} R⊕")
col3.metric("Período mediano", f"{df['koi_period'].median():.2f} dias")

st.markdown("---")

df_temp = df[df["koi_teq"] <= df["koi_teq"].quantile(0.95)]
df_raio = df[df["koi_prad"] <= 20].copy()
df_periodo = df[df["koi_period"] <= df["koi_period"].quantile(0.95)]

def classificar_raio(raio):
    if raio <= 1.5:
        return "Rochosos"
    elif raio <= 4:
        return "Super-Terras / Mini-Netunos"
    elif raio <= 10:
        return "Gigantes médios"
    else:
        return "Gigantes gasosos"

df_raio["categoria_raio"] = df_raio["koi_prad"].apply(classificar_raio)

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("Temperatura dos exoplanetas")

    fig_temp = px.histogram(
        df_temp,
        x="koi_teq",
        nbins=35,
        template="plotly_dark",
        labels={"koi_teq": "Temperatura de equilíbrio [K]"}
    )

    fig_temp.update_layout(
        height=430,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Temperatura de equilíbrio [K]",
        yaxis_title="Quantidade de observações"
    )

    st.plotly_chart(fig_temp, use_container_width=True)

    st.markdown("""
    <p style="
        font-size: 16px;
        color: #cfd8ff;
        line-height: 1.6;
        margin-top: 10px;
    ">
    A temperatura de equilíbrio é uma estimativa da temperatura do planeta baseada na energia recebida de sua estrela.
    O gráfico mostra que muitos exoplanetas observados pelo Kepler apresentam temperaturas elevadas, o que pode estar
    relacionado à proximidade desses planetas em relação às suas estrelas.
    </p>
    """, unsafe_allow_html=True)

with col_graf2:
    st.subheader("Tipos por tamanho estimado")

    contagem_raio = df_raio["categoria_raio"].value_counts().reset_index()
    contagem_raio.columns = ["categoria", "quantidade"]

    ordem = [
        "Rochosos",
        "Super-Terras / Mini-Netunos",
        "Gigantes médios",
        "Gigantes gasosos"
    ]

    contagem_raio["categoria"] = pd.Categorical(
        contagem_raio["categoria"],
        categories=ordem,
        ordered=True
    )

    contagem_raio = contagem_raio.sort_values("categoria")

    fig_raio = px.bar(
        contagem_raio,
        x="categoria",
        y="quantidade",
        text="quantidade",
        template="plotly_dark",
        labels={
            "categoria": "Categoria",
            "quantidade": "Quantidade"
        }
    )

    fig_raio.update_traces(
    marker_color="#FFE699"
)

    fig_raio.update_traces(textposition="outside")

    fig_raio.update_layout(
        height=430,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="",
        yaxis_title="Quantidade de observações"
    )

    st.plotly_chart(fig_raio, use_container_width=True)

    st.markdown("""
    <p style="
        font-size: 16px;
        color: #cfd8ff;
        line-height: 1.6;
        margin-top: 10px;
    ">
    Os exoplanetas foram agrupados de acordo com seu tamanho estimado. Os planetas rochosos possuem dimensões próximas
    às da Terra, enquanto as Super-Terras são maiores que a Terra, mas menores que Netuno. Já os Mini-Netunos apresentam
    tamanhos intermediários e provavelmente possuem atmosferas mais espessas e composição diferente da dos planetas rochosos.
    O gráfico mostra que as Super-Terras e os Mini-Netunos representam a maior parcela dos exoplanetas observados pelo
    telescópio Kepler. Embora sejam comuns em outros sistemas estelares, não existe um exemplo conhecido desses tipos
    de planeta em nosso Sistema Solar.
    </p>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("Período orbital dos exoplanetas")

fig_periodo = px.histogram(
    df_periodo,
    x="koi_period",
    nbins=40,
    template="plotly_dark",
    labels={"koi_period": "Período orbital [dias]"}
)

fig_periodo.update_layout(
    height=430,
    margin=dict(l=20, r=20, t=40, b=20),
    xaxis_title="Período orbital [dias]",
    yaxis_title="Quantidade de observações"
)

st.plotly_chart(fig_periodo, use_container_width=True)

st.markdown("""
<p style="
    font-size: 16px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 10px;
    margin-bottom: 30px;
">
O período orbital representa quanto tempo um planeta leva para completar uma volta ao redor de sua estrela.
Quanto mais próximo o planeta está da estrela, mais rápida tende a ser sua órbita. Por isso, muitos exoplanetas
observados apresentam períodos de apenas alguns dias ou semanas. Além disso, planetas com órbitas curtas passam
mais vezes em frente à estrela durante o período de observação do telescópio Kepler, produzindo mais eventos de trânsito
e aumentando as chances de serem detectados.
</p>
""", unsafe_allow_html=True)

with st.expander("Ver amostra dos dados planetários"):
    st.dataframe(
        df[[
            "koi_disposition",
            "koi_period",
            "koi_duration",
            "koi_depth",
            "koi_prad",
            "koi_teq",
            "koi_insol",
            "kepler_name"
        ]].head(10),
        use_container_width=True
    )