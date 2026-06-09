import streamlit as st
import pandas as pd
import plotly.express as px


from menu import mostrar_menu

mostrar_menu()

st.set_page_config(
    page_title="Relações",
    page_icon="✧",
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

st.title("✧ Relações")

st.markdown("""
<p style="
    font-size: 18px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 25px;
    margin-bottom: 35px;
">
Esta seção investiga como algumas variáveis astronômicas se relacionam entre si. Em vez de analisar apenas valores isolados,
os gráficos ajudam a perceber padrões entre energia recebida, temperatura dos planetas e características das estrelas.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

df_rel = df[
    (df["koi_insol"] <= df["koi_insol"].quantile(0.95)) &
    (df["koi_teq"] <= df["koi_teq"].quantile(0.95)) &
    (df["koi_steff"] >= df["koi_steff"].quantile(0.01)) &
    (df["koi_steff"] <= df["koi_steff"].quantile(0.99)) &
    (df["koi_smass"] >= df["koi_smass"].quantile(0.01)) &
    (df["koi_smass"] <= df["koi_smass"].quantile(0.99))
].copy()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Insolação × Temperatura do planeta")

    fig_insol = px.scatter(
        df_rel,
        x="koi_insol",
        y="koi_teq",
        template="plotly_dark",
        labels={
            "koi_insol": "Insolação [fluxo terrestre]",
            "koi_teq": "Temperatura de equilíbrio [K]"
        },
        opacity=0.6
    )

    fig_insol.update_traces(
        marker=dict(
            color="rgb(255, 223, 120)",
            size=6,
            line=dict(width=0)
        )
    )

    fig_insol.update_layout(
        height=450,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Insolação [fluxo terrestre]",
        yaxis_title="Temperatura de equilíbrio [K]",
        showlegend=False
    )

    st.plotly_chart(fig_insol, use_container_width=True)

    st.markdown("""
    <p style="
        font-size: 16px;
        color: #cfd8ff;
        line-height: 1.6;
        margin-top: 10px;
    ">
    A insolação indica quanta energia o planeta recebe de sua estrela, usando a Terra como referência. Valores maiores
    significam que o planeta recebe mais energia do que a Terra. O gráfico mostra que, em geral, planetas com maior insolação
    também apresentam temperaturas de equilíbrio mais altas.
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("Massa da estrela × Temperatura da estrela")

    fig_massa_temp = px.scatter(
        df_rel,
        x="koi_smass",
        y="koi_steff",
        template="plotly_dark",
        labels={
            "koi_smass": "Massa estelar [massas solares]",
            "koi_steff": "Temperatura efetiva [K]"
        },
        opacity=0.6
    )

    fig_massa_temp.update_traces(
        marker=dict(
            color="rgb(255, 230, 153)",
            size=6,
            line=dict(width=0)
        )
    )

    fig_massa_temp.update_layout(
        height=450,
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis_title="Massa estelar [massas solares]",
        yaxis_title="Temperatura efetiva [K]",
        showlegend=False
    )

    st.plotly_chart(fig_massa_temp, use_container_width=True)

    st.markdown("""
    <p style="
        font-size: 16px;
        color: #cfd8ff;
        line-height: 1.6;
        margin-top: 10px;
    ">
    A massa da estrela está relacionada à quantidade de energia que ela consegue produzir. No gráfico, é possível observar
    que estrelas mais massivas tendem a apresentar temperaturas mais elevadas. Isso acontece porque estrelas com mais massa
    comprimem mais intensamente seu interior, favorecendo maior produção de energia.
    </p>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("Temperatura da estrela × Temperatura do planeta")

fig_temp_temp = px.scatter(
    df_rel,
    x="koi_steff",
    y="koi_teq",
    color="koi_insol",
    color_continuous_scale="YlOrBr",
    template="plotly_dark",
    labels={
        "koi_steff": "Temperatura da estrela [K]",
        "koi_teq": "Temperatura do planeta [K]",
        "koi_insol": "Insolação"
    },
    opacity=0.7
)

fig_temp_temp.update_traces(
    marker=dict(
        size=6,
        line=dict(width=0)
    )
)

fig_temp_temp.update_layout(
    height=500,
    margin=dict(l=20, r=20, t=40, b=20),
    xaxis_title="Temperatura da estrela [K]",
    yaxis_title="Temperatura do planeta [K]",
    coloraxis_colorbar=dict(
        title="Insolação"
    )
)

st.plotly_chart(fig_temp_temp, use_container_width=True)

st.markdown("""
<p style="
    font-size: 16px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 10px;
    margin-bottom: 30px;
">
Este gráfico compara a temperatura da estrela com a temperatura estimada do planeta. A cor dos pontos representa a insolação,
ou seja, a energia recebida pelo planeta. Isso mostra que a temperatura do planeta não depende apenas da estrela em si:
a quantidade de energia recebida, influenciada pela distância orbital, também tem papel essencial.
</p>
""", unsafe_allow_html=True)

with st.expander("Ver amostra dos dados usados nas relações"):
    st.dataframe(
        df[[
            "koi_disposition",
            "koi_insol",
            "koi_teq",
            "koi_steff",
            "koi_smass",
            "koi_srad",
            "kepler_name"
        ]].head(10),
        use_container_width=True
    )