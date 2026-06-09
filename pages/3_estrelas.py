import streamlit as st
import pandas as pd
import plotly.express as px



from menu import mostrar_menu

mostrar_menu()

st.set_page_config(
    page_title="Estrelas",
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

st.title("✦ Estrelas")

st.markdown("""
<p style="
    font-size: 18px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 25px;
    margin-bottom: 35px;
">
Esta seção analisa características das estrelas hospedeiras observadas pelo telescópio espacial Kepler.
Temperatura, massa e brilho aparente ajudam a compreender os diferentes ambientes onde os exoplanetas foram detectados.
</p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

col1.metric("Temperatura mediana", f"{df['koi_steff'].median():.0f} K")
col2.metric("Massa mediana", f"{df['koi_smass'].median():.2f} M☉")
col3.metric("Magnitude mediana", f"{df['koi_kepmag'].median():.2f}")

st.markdown("---")

df_temp_estelar = df[
    (df["koi_steff"] >= df["koi_steff"].quantile(0.01)) &
    (df["koi_steff"] <= df["koi_steff"].quantile(0.99))
]

df_massa = df[
    (df["koi_smass"] >= df["koi_smass"].quantile(0.01)) &
    (df["koi_smass"] <= df["koi_smass"].quantile(0.99))
]

df_mag = df[
    (df["koi_kepmag"] >= df["koi_kepmag"].quantile(0.01)) &
    (df["koi_kepmag"] <= df["koi_kepmag"].quantile(0.99))
]

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("Temperatura das estrelas")

    fig_temp = px.histogram(
        df_temp_estelar,
        x="koi_steff",
        nbins=40,
        template="plotly_dark",
        labels={"koi_steff": "Temperatura efetiva [K]"}
    )

    fig_temp.update_layout(
        height=430,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Temperatura efetiva [K]",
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
    A temperatura da estrela pode ser entendida como uma medida da energia que ela emite. Como os planetas não produzem
    luz própria, eles dependem da energia recebida de suas estrelas. Por isso, a temperatura estelar é uma das características
    mais importantes para compreender o ambiente de um sistema planetário. Estrelas mais quentes tendem a emitir mais radiação,
    enquanto estrelas mais frias emitem menos energia. Para comparação, o Sol possui aproximadamente 5.778 K. O gráfico mostra
    que grande parte das estrelas observadas pelo telescópio Kepler apresenta temperaturas próximas à do Sol, embora também
    existam estrelas significativamente mais frias e mais quentes.
    </p>
    """, unsafe_allow_html=True)

with col_graf2:
    st.subheader("Massa das estrelas")

    fig_massa = px.histogram(
        df_massa,
        x="koi_smass",
        nbins=35,
        template="plotly_dark",
        labels={"koi_smass": "Massa estelar [massas solares]"}
    )

    fig_massa.update_traces(
        marker_color="rgb(255, 223, 120)"
    )

    fig_massa.update_layout(
        height=430,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Massa estelar [M☉]",
        yaxis_title="Quantidade de observações"
    )

    st.plotly_chart(fig_massa, use_container_width=True)

    st.markdown("""
    <p style="
        font-size: 16px;
        color: #cfd8ff;
        line-height: 1.6;
        margin-top: 10px;
    ">
    A massa estelar é comparada à massa do Sol. Valores próximos de 1 indicam estrelas semelhantes ao Sol,
    enquanto valores menores ou maiores representam estrelas menos ou mais massivas. A massa influencia a temperatura,
    a luminosidade e a evolução da estrela ao longo do tempo. Por exemplo, uma estrela mais massiva pode emitir mais energia,
    afetando a temperatura e as condições dos planetas que orbitam ao seu redor.
    </p>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("Magnitude Kepler")

fig_mag = px.histogram(
    df_mag,
    x="koi_kepmag",
    nbins=35,
    template="plotly_dark",
    labels={"koi_kepmag": "Magnitude Kepler [mag]"}
)

fig_mag.update_layout(
    height=430,
    margin=dict(l=20, r=20, t=40, b=20),
    xaxis_title="Magnitude Kepler [mag]",
    yaxis_title="Quantidade de observações"
)

st.plotly_chart(fig_mag, use_container_width=True)

st.markdown("""
<p style="
    font-size: 16px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 10px;
    margin-bottom: 30px;
">
A magnitude Kepler representa o brilho aparente da estrela observado pelo telescópio. Nessa escala, valores menores
indicam estrelas mais brilhantes, enquanto valores maiores indicam estrelas mais fracas. Esse dado é importante porque
estrelas mais brilhantes geralmente permitem medições mais claras dos trânsitos planetários.
</p>
""", unsafe_allow_html=True)

with st.expander("Ver amostra dos dados estelares"):
    st.dataframe(
        df[[
            "koi_disposition",
            "koi_steff",
            "koi_slogg",
            "koi_srad",
            "koi_smass",
            "koi_kepmag",
            "kepler_name"
        ]].head(10),
        use_container_width=True
    )