import joblib
import pandas as pd
import numpy as np

# Carregar o modelo e o encoder
modelo = joblib.load("modelo_exoplanetas_xgb.pkl")
label_encoder = joblib.load("label_encoder.pkl")

print("Modelo carregado com sucesso!")
print("Encoder carregado com sucesso!")

# Carregar o dataset
df = pd.read_csv("kepler_observations_final_v2.csv", comment="#")

# Renomear as colunas igual ao notebook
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

# Remover linhas com valores vazios nas colunas do modelo
df_teste = df.dropna(subset=colunas_modelo).copy()

# Pegar uma linha real do dataset
entrada = df_teste[colunas_modelo].iloc[[0]].copy()

print("\nDados originais usados no teste:")
print(entrada)

# Aplicar o mesmo log usado no treinamento
cols_log = [
    "periodo_Orbital_Dias",
    "profundidade_transito_ppm",
    "raio_planeta_terras",
    "fluxo_insolacao_terra",
    "relacao_sinal_ruido"
]

entrada[cols_log] = np.log1p(entrada[cols_log])

# Fazer previsão
predicao = modelo.predict(entrada)

# Traduzir número para classe
classe = label_encoder.inverse_transform(predicao)

print("\nPrevisão numérica:")
print(predicao)

print("\nClasse prevista:")
print(classe[0])