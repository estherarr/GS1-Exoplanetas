import streamlit as st
import pandas as pd
import numpy as np
import joblib

from menu import mostrar_menu


# Configuração da página
st.set_page_config(
    page_title="Simulador IA | Kepler",
    page_icon="✹",
    layout="wide"
)

mostrar_menu()


# Estilo visual da página
st.markdown("""
<style>
    .main {
        background-color: #0b1020;
    }

    .titulo {
        font-size: 2.4rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.2rem;
    }

    .subtitulo {
        font-size: 1.05rem;
        color: #c7c9d9;
        margin-bottom: 2rem;
    }

    .resultado-confirmed {
        background: rgba(255, 223, 120, 0.15);
        border: 1px solid rgba(255, 223, 120, 0.7);
        border-radius: 18px;
        padding: 1.4rem;
        color: #fff4c2;
        font-size: 1.2rem;
        font-weight: 700;
        text-align: center;
    }

    .resultado-false {
        background: rgba(255, 120, 120, 0.13);
        border: 1px solid rgba(255, 120, 120, 0.7);
        border-radius: 18px;
        padding: 1.4rem;
        color: #ffd1d1;
        font-size: 1.2rem;
        font-weight: 700;
        text-align: center;
    }

    .aviso {
        background: rgba(120, 170, 255, 0.10);
        border: 1px solid rgba(120, 170, 255, 0.35);
        border-radius: 16px;
        padding: 1rem;
        color: #dbe7ff;
        margin-top: 1rem;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)


# Funções de carregamento
@st.cache_resource
def carregar_modelo():
    modelo = joblib.load("modelo_exoplanetas_xgb.pkl")
    encoder = joblib.load("label_encoder.pkl")
    return modelo, encoder


@st.cache_data
def carregar_dados():
    df = pd.read_csv("kepler_observations_final_v2.csv", comment="#")

    df = df.rename(columns={
        "loc_rowid": "ID",
        "koi_disposition": "classificacao",
        "koi_period": "periodo_Orbital_Dias",
        "koi_impact": "parametro_Impacto",
        "koi_duration": "duracao_transito_horas",
        "koi_depth": "profundidade_transito_ppm",
        "koi_prad": "raio_planeta_terras",
        "koi_teq": "temperatura_equilibrio_k",
        "koi_insol": "fluxo_insolacao_terra",
        "koi_model_snr": "relacao_sinal_ruido",
        "koi_steff": "temperatura_estrela_k",
        "koi_slogg": "gravidade_superficial_estrela",
        "koi_srad": "raio_estrela_solar",
        "koi_smass": "massa_estrela_solar",
        "koi_kepmag": "magnitude_kepler",
        "kepler_name": "nome_kepler"
    })

    return df


def intervalo_coluna(df, coluna, valor_atual):
    minimo = float(df[coluna].quantile(0.01))
    maximo = float(df[coluna].quantile(0.99))

    if valor_atual < minimo:
        minimo = float(valor_atual)

    if valor_atual > maximo:
        maximo = float(valor_atual)

    return minimo, maximo


def preparar_entrada(dados):
    entrada = pd.DataFrame([dados])

    cols_log = [
        "periodo_Orbital_Dias",
        "profundidade_transito_ppm",
        "raio_planeta_terras",
        "fluxo_insolacao_terra",
        "relacao_sinal_ruido"
    ]

    entrada[cols_log] = np.log1p(entrada[cols_log])

    return entrada


# Carregar arquivos
modelo, label_encoder = carregar_modelo()
df = carregar_dados()


# Colunas usadas pelo modelo
colunas_modelo = [
    "periodo_Orbital_Dias",
    "parametro_Impacto",
    "duracao_transito_horas",
    "profundidade_transito_ppm",
    "raio_planeta_terras",
    "temperatura_equilibrio_k",
    "fluxo_insolacao_terra",
    "relacao_sinal_ruido",
    "temperatura_estrela_k",
    "gravidade_superficial_estrela",
    "raio_estrela_solar",
    "massa_estrela_solar",
    "magnitude_kepler"
]


# Limpar dados vazios
df_modelo = df.dropna(subset=colunas_modelo).copy()


df_modelo["nome_exibicao"] = df_modelo.apply(
    lambda linha: f"ID {int(linha['ID'])} | {linha['nome_kepler'] if pd.notna(linha['nome_kepler']) else 'Sem nome Kepler'}",
    axis=1
)


# Cabeçalho
st.markdown('<div class="titulo">✹ Simulador IA</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitulo">Escolha uma observação real da missão Kepler e deixe o modelo de Machine Learning classificar o objeto observado.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="aviso">
Este simulador utiliza um modelo XGBoost treinado para classificar observações como <b>CONFIRMED</b> ou <b>FALSE POSITIVE</b>.
A classificação original do dataset ficará oculta até a análise, para que a previsão da IA possa ser comparada depois.
</div>
""", unsafe_allow_html=True)


# Seleção de observação real
st.subheader("1. Escolha uma observação real do dataset")

observacao_escolhida = st.selectbox(
    "Selecione um objeto observado pelo Kepler:",
    df_modelo["nome_exibicao"].tolist()
)

linha = df_modelo[df_modelo["nome_exibicao"] == observacao_escolhida].iloc[0]


st.markdown("### Dados originais da observação")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("ID da observação", int(linha["ID"]))

with col2:
    st.metric("Raio do planeta", f"{linha['raio_planeta_terras']:.2f} × raio da Terra")
    
with col3:
    st.metric("Temperatura", f"{linha['temperatura_equilibrio_k']:.0f} K")

with col4:
    st.metric("Período orbital", f"{linha['periodo_Orbital_Dias']:.2f} dias")


with st.expander("Ver todas as variáveis usadas pelo modelo"):
    st.dataframe(linha[colunas_modelo].to_frame(name="Valor"))


# Modo exploratório
st.subheader("2. Ajuste os valores para simular novos cenários")

modo_exploratorio = st.checkbox("Ativar modo exploratório")

dados_usuario = {}

if not modo_exploratorio:
    for coluna in colunas_modelo:
        dados_usuario[coluna] = float(linha[coluna])

    st.info("Modo simples ativado: o modelo usará os dados originais da observação selecionada.")

else:
    st.markdown("Altere os principais valores e observe como o modelo responde.")

    c1, c2 = st.columns(2)

    with c1:
        min_v, max_v = intervalo_coluna(df_modelo, "periodo_Orbital_Dias", linha["periodo_Orbital_Dias"])
        dados_usuario["periodo_Orbital_Dias"] = st.slider(
            "Período orbital em dias",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["periodo_Orbital_Dias"])
        )

        min_v, max_v = intervalo_coluna(df_modelo, "raio_planeta_terras", linha["raio_planeta_terras"])
        dados_usuario["raio_planeta_terras"] = st.slider(
            "Raio do planeta em raios da Terra",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["raio_planeta_terras"])
        )

        min_v, max_v = intervalo_coluna(df_modelo, "temperatura_equilibrio_k", linha["temperatura_equilibrio_k"])
        dados_usuario["temperatura_equilibrio_k"] = st.slider(
            "Temperatura de equilíbrio do planeta em K",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["temperatura_equilibrio_k"])
        )

        min_v, max_v = intervalo_coluna(df_modelo, "fluxo_insolacao_terra", linha["fluxo_insolacao_terra"])
        dados_usuario["fluxo_insolacao_terra"] = st.slider(
            "Insolação recebida em relação à Terra",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["fluxo_insolacao_terra"])
        )

    with c2:
        min_v, max_v = intervalo_coluna(df_modelo, "temperatura_estrela_k", linha["temperatura_estrela_k"])
        dados_usuario["temperatura_estrela_k"] = st.slider(
            "Temperatura da estrela em K",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["temperatura_estrela_k"])
        )

        min_v, max_v = intervalo_coluna(df_modelo, "massa_estrela_solar", linha["massa_estrela_solar"])
        dados_usuario["massa_estrela_solar"] = st.slider(
            "Massa da estrela em massas solares",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["massa_estrela_solar"])
        )

        min_v, max_v = intervalo_coluna(df_modelo, "magnitude_kepler", linha["magnitude_kepler"])
        dados_usuario["magnitude_kepler"] = st.slider(
            "Magnitude Kepler",
            min_value=min_v,
            max_value=max_v,
            value=float(linha["magnitude_kepler"])
        )

    with st.expander("Ajustes avançados"):
        dados_usuario["parametro_Impacto"] = st.number_input(
            "Parâmetro de impacto",
            value=float(linha["parametro_Impacto"])
        )

        dados_usuario["duracao_transito_horas"] = st.number_input(
            "Duração do trânsito em horas",
            value=float(linha["duracao_transito_horas"])
        )

        dados_usuario["profundidade_transito_ppm"] = st.number_input(
            "Profundidade do trânsito em ppm",
            value=float(linha["profundidade_transito_ppm"]),
            min_value=0.0
        )

        dados_usuario["relacao_sinal_ruido"] = st.number_input(
            "Relação sinal-ruído",
            value=float(linha["relacao_sinal_ruido"]),
            min_value=0.0
        )

        dados_usuario["gravidade_superficial_estrela"] = st.number_input(
            "Gravidade superficial da estrela",
            value=float(linha["gravidade_superficial_estrela"])
        )

        dados_usuario["raio_estrela_solar"] = st.number_input(
            "Raio da estrela em raios solares",
            value=float(linha["raio_estrela_solar"]),
            min_value=0.0
        )


# Garantir ordem correta das colunas
dados_usuario = {coluna: dados_usuario[coluna] for coluna in colunas_modelo}


# Previsão
st.subheader("3. Resultado da IA")

if st.button("Classificar observação com IA"):
    entrada = preparar_entrada(dados_usuario)

    predicao = modelo.predict(entrada)
    classe_prevista = label_encoder.inverse_transform(predicao)[0]

    if hasattr(modelo, "predict_proba"):
        probabilidades = modelo.predict_proba(entrada)[0]
        confianca = float(np.max(probabilidades)) * 100
    else:
        confianca = None

    if classe_prevista == "CONFIRMED":
        st.markdown(
            '<div class="resultado-confirmed">Resultado: Possível exoplaneta confirmado</div>',
            unsafe_allow_html=True
        )

        st.write(
            "O modelo identificou padrões semelhantes aos de observações classificadas como exoplanetas confirmados."
        )

    else:
        st.markdown(
            '<div class="resultado-false">Resultado: Provável falso positivo</div>',
            unsafe_allow_html=True
        )

        st.write(
            "O modelo identificou padrões mais próximos de observações descartadas como falsos positivos."
        )

    if confianca is not None:
        st.metric("Confiança do modelo", f"{confianca:.2f}%")

    st.markdown("### Comparação com o registro original")

    classificacao_original = linha["classificacao"]

    if classe_prevista == classificacao_original:
        st.success(
            f"O modelo concordou com o registro original do dataset: {classificacao_original}."
        )
    else:
        st.warning(
            f"O modelo previu {classe_prevista}, mas o registro original do dataset é {classificacao_original}."
        )

    with st.expander("Ver dados enviados para o modelo"):
        st.dataframe(pd.DataFrame([dados_usuario]))

    st.markdown("""
    <div class="aviso">
    Interpretação: este resultado representa uma classificação automatizada baseada nos padrões aprendidos pelo modelo.
    Em astronomia real, a confirmação de um exoplaneta depende de análises adicionais, validações estatísticas e observações complementares.
    </div>
    """, unsafe_allow_html=True)