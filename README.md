# FIAP - Faculdade de Informática e Administração Paulista

## GS1 Exoplanetas

GRUPO ACADÊMICO IA

## 👨‍🎓 Integrantes

* Esther Barbosa Barreto
* Arthur Freitas Camacho da Silva
* Lucas Ramalho Paiva
* Maria Carolina Correa Tozelli
* Andrews Oliveira

## 👩‍🏫 Professores

### Tutor(a)

 Sabrina Otoni

### Coordenador(a)

 André Godoi

---

# 📜 Descrição

O projeto **GS1 Exoplanetas** é uma Prova de Conceito desenvolvida para a Global Solution da FIAP, com foco na análise de dados espaciais e na aplicação introdutória de Inteligência Artificial.

A proposta do projeto é transformar dados astronômicos da missão Kepler, disponibilizados em formato tabular, em uma experiência visual, interativa e acessível. A missão Kepler foi responsável por observar milhares de estrelas e identificar possíveis exoplanetas por meio de variações de brilho, associadas ao método de trânsito planetário.

O problema abordado pelo projeto está relacionado à dificuldade de interpretação de grandes volumes de dados científicos. Quando apresentados apenas em tabelas, dados como período orbital, raio estimado do planeta, temperatura de equilíbrio, insolação recebida e características da estrela podem ser difíceis de compreender. Por isso, a solução desenvolvida organiza essas informações em um dashboard interativo, permitindo a análise visual das observações e a identificação de padrões relevantes.

A aplicação foi construída em **Python**, utilizando **Streamlit** para a interface web, **Pandas** para manipulação dos dados, **Plotly** para criação dos gráficos e **XGBoost** para a etapa de Machine Learning. O dashboard apresenta páginas dedicadas à visão geral do dataset, características dos planetas, características das estrelas, relações entre variáveis astronômicas e conclusões.

Além da análise exploratória, o projeto inclui um **Simulador IA**, que utiliza um modelo de Machine Learning treinado para classificar observações como **CONFIRMED** ou **FALSE POSITIVE**. O usuário pode selecionar uma observação real do dataset, visualizar seus dados principais e solicitar que o modelo realize a classificação. Também é possível ativar um modo exploratório, alterando valores como período orbital, raio do planeta, temperatura, insolação e características da estrela para observar como essas mudanças influenciam a previsão do modelo.

O uso de sensores físicos, ESP32 ou automação embarcada não foi aplicado diretamente, pois a proposta trabalha com dados astronômicos públicos da missão Kepler. Nesse contexto, a coleta de dados ocorre a partir de uma base científica já disponibilizada, sendo mais coerente aplicar técnicas de análise de dados, visualização e Machine Learning.

Dessa forma, o projeto integra conceitos de programação, análise de dados, visualização, organização de repositório, documentação técnica e Inteligência Artificial introdutória.

---

# 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

```text
GS1-Exoplanetas/
├── .streamlit/
│   └── config.toml
├── pages/
│   ├── 1_visao_geral.py
│   ├── 2_planetas.py
│   ├── 3_estrelas.py
│   ├── 4_relacoes.py
│   ├── 5_conclusoes.py
│   └── 6_simulador_ia.py
├── app.py
├── menu.py
├── kepler_observations_final_v2.csv
├── global_solution.ipynb
├── label_encoder.pkl
├── modelo_exoplanetas_xgb.pkl
├── requirements.txt
├── teste_modelo.py
└── README.md
```

## `.streamlit/`

Contém arquivos de configuração do Streamlit. O arquivo `config.toml` foi utilizado para ajustar o comportamento da navegação da aplicação.

## `pages/`

Contém as páginas secundárias do dashboard Streamlit:

* `1_visao_geral.py`: apresenta a visão geral do dataset e a distribuição das classificações;
* `2_planetas.py`: analisa características dos exoplanetas, como raio, temperatura e período orbital;
* `3_estrelas.py`: apresenta dados relacionados às estrelas observadas;
* `4_relacoes.py`: explora relações entre variáveis planetárias e estelares;
* `5_conclusoes.py`: resume os principais aprendizados obtidos na análise;
* `6_simulador_ia.py`: página interativa que utiliza Machine Learning para classificar observações.

## `app.py`

Arquivo principal da aplicação. Ele contém a página inicial do dashboard e serve como ponto de entrada do projeto.

## `menu.py`

Arquivo responsável pela construção do menu lateral personalizado utilizado nas páginas do Streamlit.

## `kepler_observations_final_v2.csv`

Dataset utilizado no projeto, contendo observações relacionadas à missão Kepler.

## `global_solution.ipynb`

Notebook utilizado no desenvolvimento e treinamento do modelo de Machine Learning. Ele documenta as etapas de preparação dos dados, tratamento das colunas, treinamento e exportação do modelo.

## `label_encoder.pkl`

Arquivo que armazena o codificador das classes utilizadas pelo modelo, permitindo converter a saída numérica da IA para rótulos como `CONFIRMED` e `FALSE POSITIVE`.

## `modelo_exoplanetas_xgb.pkl`

Modelo de Machine Learning treinado com XGBoost para classificar observações do dataset.

## `requirements.txt`

Arquivo com as bibliotecas necessárias para executar o projeto.

## `teste_modelo.py`

Script auxiliar utilizado para testar o carregamento do modelo e do encoder antes da integração com o Streamlit.

## `README.md`

Arquivo de documentação geral do projeto.

---

# 🔧 Como executar o código

## Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

* Python 3.12 ou superior;
* Visual Studio Code ou outro editor de código;
* Git, caso deseje clonar o repositório;
* Navegador web para visualizar a aplicação Streamlit.

## Bibliotecas utilizadas

As principais bibliotecas utilizadas estão listadas no arquivo `requirements.txt`:

```txt
streamlit
pandas
plotly
numpy
scikit-learn==1.6.1
xgboost==3.2.0
joblib
```

## Passo a passo para execução

### 1. Clonar o repositório

```bash
git clone https://github.com/estherarr/GS1-Exoplanetas.git
```

### 2. Acessar a pasta do projeto

```bash
cd GS1-Exoplanetas
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

Caso o comando acima não funcione, utilize:

```bash
python -m pip install -r requirements.txt
```

### 4. Executar o dashboard

```bash
streamlit run app.py
```

Após executar o comando, o Streamlit abrirá a aplicação no navegador.

---

# 🧠 Funcionamento da solução

A solução foi dividida em duas partes principais: análise exploratória dos dados e simulação com Inteligência Artificial.

## Análise exploratória

O dashboard apresenta diferentes páginas com gráficos, métricas e explicações sobre os dados da missão Kepler. A análise permite observar:

* a quantidade de observações por classificação;
* características gerais dos exoplanetas;
* distribuição de temperatura, raio e período orbital;
* características das estrelas observadas;
* relações entre insolação, temperatura planetária, massa estelar e temperatura estelar.

## Simulador IA

O simulador utiliza um modelo XGBoost treinado para classificar observações como:

* `CONFIRMED`: possível exoplaneta confirmado;
* `FALSE POSITIVE`: provável falso positivo.

O usuário seleciona uma observação real do dataset, visualiza seus dados principais e solicita a classificação por IA. Em seguida, o sistema apresenta:

* resultado previsto pelo modelo;
* confiança da previsão;
* comparação com a classificação original do dataset;
* dados enviados ao modelo.

Também há um modo exploratório, no qual o usuário pode alterar valores e observar como o modelo responde a novos cenários.

---

# 🏗️ Arquitetura da solução

A arquitetura do projeto segue o seguinte fluxo:

```text
Dataset Kepler
      ↓
Tratamento e manipulação com Pandas
      ↓
Análise exploratória e gráficos no Streamlit
      ↓
Treinamento do modelo no notebook
      ↓
Exportação do modelo e do encoder em arquivos .pkl
      ↓
Integração do modelo ao dashboard
      ↓
Simulador IA para classificação de observações
```

O arquivo `global_solution.ipynb` documenta a etapa de preparação e treinamento do modelo. Já o arquivo `6_simulador_ia.py` realiza a integração prática do modelo com a interface Streamlit.

---

# 💻 Tecnologias utilizadas

* Python;
* Streamlit;
* Pandas;
* NumPy;
* Plotly;
* Scikit-learn;
* XGBoost;
* Joblib;
* Git e GitHub;
* Jupyter Notebook.

---

# 📊 Resultados obtidos

O projeto resultou em um dashboard funcional capaz de apresentar dados astronômicos de maneira visual e interativa.

Entre os principais resultados, destacam-se:

* visualização da distribuição das classificações das observações;
* análise das características dos planetas detectados;
* análise das características das estrelas;
* identificação de relações entre variáveis astronômicas;
* criação de um simulador interativo com Machine Learning;
* comparação entre previsão do modelo e registro original do dataset.

A solução demonstra como dados científicos podem ser organizados e analisados com ferramentas de programação e Inteligência Artificial introdutória.

---

# 📌 Decisões do grupo

Durante o desenvolvimento, o grupo optou por construir um dashboard em Streamlit por ser uma ferramenta adequada para prototipação rápida de aplicações em Python.

A escolha do dataset da missão Kepler ocorreu por sua relação direta com o tema de economia espacial e exploração científica. A base permite trabalhar com dados reais, aplicar análise exploratória e criar visualizações significativas.

O uso de Machine Learning foi incorporado por meio de um modelo XGBoost, com o objetivo de tornar a solução mais interativa e demonstrar a aplicação prática de IA no contexto do curso.

Sensores físicos e ESP32 não foram utilizados porque a coleta de dados astronômicos não se aplica diretamente a sensores locais. Em vez disso, o projeto utiliza uma base científica pública, tornando a análise de dados e o modelo de IA mais coerentes com a proposta.

---

# 📄 Licença

Projeto acadêmico desenvolvido para a Global Solution da FIAP.
