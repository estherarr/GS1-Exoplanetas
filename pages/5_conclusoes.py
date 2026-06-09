import streamlit as st

from menu import mostrar_menu

mostrar_menu()

st.set_page_config(
    page_title="Conclusões",
    page_icon="✎",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    max-width: 95%;
    padding-top: 3rem;
}

.card-conclusao {
    background-color: rgba(255, 255, 255, 0.06);
    padding: 24px;
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #e8ecff;
    margin-bottom: 18px;
}

.card-conclusao h3 {
    color: white;
    margin-bottom: 10px;
}

.card-conclusao p {
    font-size: 16px;
    line-height: 1.6;
    color: #cfd8ff;
}

.caixa-final {
    background-color: rgba(255, 223, 120, 0.13);
    padding: 26px;
    border-radius: 18px;
    border: 1px solid rgba(255, 223, 120, 0.35);
    color: #fff3c4;
    font-size: 17px;
    line-height: 1.7;
    margin-top: 25px;
}
</style>
""", unsafe_allow_html=True)

st.title("✺ Conclusões")

st.markdown("""
<p style="
    font-size: 18px;
    color: #cfd8ff;
    line-height: 1.6;
    margin-top: 25px;
    margin-bottom: 35px;
">
A análise exploratória das observações do telescópio espacial Kepler permitiu identificar padrões importantes
sobre exoplanetas, estrelas hospedeiras e relações entre variáveis astronômicas. Esta página resume os principais
resultados observados no dashboard.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card-conclusao">
        <h3>1. O dataset reúne diferentes estágios de observação</h3>
        <p>
        A visão geral mostrou que o conjunto de dados contém exoplanetas confirmados, candidatos,
        objetos ainda não classificados e falsos positivos. Essa diversidade é importante porque reflete
        o processo real de investigação astronômica: nem todo sinal detectado inicialmente representa um planeta confirmado.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card-conclusao">
        <h3>2. Super-Terras e Mini-Netunos se destacam no conjunto analisado</h3>
        <p>
        Na página de planetas, o gráfico de tipos por tamanho estimado mostrou que os mundos intermediários,
        como Super-Terras e Mini-Netunos, representam uma parcela expressiva das observações. Esse resultado
        é interessante porque esses tipos de planeta são comuns em outros sistemas estelares, mas não possuem
        um equivalente conhecido em nosso Sistema Solar.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card-conclusao">
        <h3>3. Órbitas curtas aparecem com maior frequência</h3>
        <p>
        O gráfico de período orbital indicou que muitos exoplanetas observados possuem órbitas de poucos dias
        ou semanas. Isso ocorre porque planetas mais próximos de suas estrelas completam voltas mais rapidamente
        e, consequentemente, produzem mais eventos de trânsito, facilitando sua detecção pelo Kepler.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card-conclusao">
        <h3>4. As características das estrelas influenciam seus planetas</h3>
        <p>
        A análise das estrelas mostrou que temperatura, massa e brilho aparente são variáveis fundamentais
        para compreender o ambiente dos exoplanetas. Estrelas mais massivas e mais quentes tendem a emitir
        mais energia, o que pode afetar diretamente a temperatura e as condições dos planetas ao seu redor.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card-conclusao">
        <h3>5. Energia recebida e temperatura planetária estão conectadas</h3>
        <p>
        Na página de relações, o gráfico entre insolação e temperatura do planeta mostrou uma tendência clara:
        planetas que recebem mais energia de suas estrelas tendem a apresentar temperaturas de equilíbrio mais elevadas.
        Esse comportamento reforça a importância da radiação estelar na análise dos ambientes planetários.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card-conclusao">
        <h3>6. Os gráficos revelam padrões físicos, não apenas números</h3>
        <p>
        Os gráficos de relação ajudaram a visualizar conexões entre variáveis, como massa e temperatura estelar,
        além da influência da insolação na temperatura dos planetas. Isso mostra que a análise de dados espaciais
        pode transformar observações astronômicas em interpretações mais acessíveis e significativas.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="caixa-final">
    O telescópio espacial Kepler revolucionou a busca por exoplanetas ao observar pequenas variações no brilho das estrelas.
    A partir desses dados, foi possível identificar milhares de mundos fora do Sistema Solar e compreender melhor a diversidade
    dos sistemas planetários presentes na galáxia. Este dashboard demonstra como programação, análise de dados e visualização
    podem transformar dados espaciais em conhecimento acessível.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<br>

<div style='text-align:center; color:#8a8fa3; font-size:14px;'>
Fonte dos dados: NASA Exoplanet Archive • Missão Kepler
</div>
""", unsafe_allow_html=True)