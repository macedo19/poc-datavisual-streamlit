import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Configuração da página
st.set_page_config(
    page_title="Hecke Power BI",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("💰 Hecke Power BI - Página Financeira")
st.markdown("Bem-vindo à página financeira da empresa Hecke Queijos. Abaixo estão os principais indicadores econômicos e gráficos de performance financeira.")

# Dados fictícios
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
regioes = ['Sul', 'Sudeste', 'Centro-Oeste', 'Norte', 'Nordeste']

dados_financeiros = pd.DataFrame({
    'Mês': meses,
    'Receita (R$ mil)': np.random.randint(80, 150, len(meses)),
    'Custo (R$ mil)': np.random.randint(40, 100, len(meses)),
})

dados_financeiros['Lucro (R$ mil)'] = dados_financeiros['Receita (R$ mil)'] - dados_financeiros['Custo (R$ mil)']
dados_financeiros['Margem (%)'] = round((dados_financeiros['Lucro (R$ mil)'] / dados_financeiros['Receita (R$ mil)']) * 100, 2)

despesas_operacionais = pd.DataFrame({
    'Categoria': ['RH', 'Logística', 'Energia', 'Marketing', 'TI'],
    'Valor (R$ mil)': np.random.randint(5, 25, 5)
})

receita_regional = pd.DataFrame({
    'Região': regioes,
    'Receita (R$ mil)': np.random.randint(20, 90, len(regioes))
})

# --- LINHA 1 ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Receita e Custos Mensais")
    fig, ax = plt.subplots()
    ax.plot(meses, dados_financeiros['Receita (R$ mil)'], label='Receita', marker='o')
    ax.plot(meses, dados_financeiros['Custo (R$ mil)'], label='Custo', marker='x')
    ax.set_title("Receita vs Custo")
    ax.set_ylabel("R$ mil")
    ax.legend()
    st.pyplot(fig)

with col2:
    st.subheader("📈 Lucro Mensal")
    fig2, ax2 = plt.subplots()
    ax2.bar(dados_financeiros['Mês'], dados_financeiros['Lucro (R$ mil)'], color='green')
    ax2.set_title("Lucro por Mês")
    ax2.set_ylabel("R$ mil")
    st.pyplot(fig2)

# --- LINHA 2 ---
col3, col4, col5 = st.columns(3)

with col3:
    st.subheader("📋 Tabela Financeira Consolidada")
    st.dataframe(dados_financeiros)

with col4:
    st.subheader("📋 Despesas Operacionais")
    st.dataframe(despesas_operacionais)

with col5:
    st.subheader("📍 Receita por Região")
    fig3, ax3 = plt.subplots()
    ax3.pie(receita_regional['Receita (R$ mil)'], labels=receita_regional['Região'], autopct='%1.1f%%')
    ax3.set_title("Distribuição da Receita Regional")
    st.pyplot(fig3)

# --- LINHA 3 ---
col6, col7 = st.columns(2)

with col6:
    st.subheader("📉 Margem de Lucro (%)")
    fig4, ax4 = plt.subplots()
    ax4.plot(meses, dados_financeiros['Margem (%)'], color='purple', marker='s')
    ax4.set_ylabel("Margem (%)")
    ax4.set_title("Evolução da Margem de Lucro")
    st.pyplot(fig4)
with col7:
    num_rows = st.slider("Number of rows", 1, 10000, 500)
    np.random.seed(42)
    data = []
    for i in range(num_rows):
        data.append(
            {
                "Preview": f"https://picsum.photos/400/200?lock={i}",
                "Views": np.random.randint(0, 1000),
                "Active": np.random.choice([True, False]),
                "Category": np.random.choice(["🤖 Vendas", "📊 Compras", "⚙️ Internos"]),
                "Progress": np.random.randint(1, 100),
            }
        )
    data = pd.DataFrame(data)

    config = {
        "Preview": st.column_config.ImageColumn(),
        "Progress": st.column_config.ProgressColumn(),
    }

    if st.toggle("Enable editing"):
        edited_data = st.data_editor(data, column_config=config, use_container_width=True)
    else:
        st.dataframe(data, column_config=config, use_container_width=True)
