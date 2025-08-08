import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(layout="wide")
st.title("Hecke Queijos - Dashboard Comercial")

with st.container(border=True):
    st.markdown(
        """
        Bem-vindo à página comercial da Hecke Queijos Artesanais.  
        Abaixo, você encontrará insights comerciais sobre vendas, estoques e desempenho por região.
        """
    )

# Dados fictícios
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
tipos_queijo = ['Minas', 'Parmesão', 'Gorgonzola', 'Brie']
regioes = ['Sul', 'Sudeste', 'Centro-Oeste', 'Norte', 'Nordeste']

vendas_mensais = pd.DataFrame({
    'Mês': meses,
    'Minas': np.random.randint(100, 300, len(meses)),
    'Parmesão': np.random.randint(80, 250, len(meses)),
    'Gorgonzola': np.random.randint(60, 200, len(meses)),
    'Brie': np.random.randint(50, 180, len(meses)),
})

estoque = pd.DataFrame({
    'Tipo de Queijo': tipos_queijo,
    'Estoque Atual (kg)': np.random.randint(200, 800, len(tipos_queijo))
})

receita_regional = pd.DataFrame({
    'Região': regioes,
    'Receita (R$ mil)': np.random.randint(20, 100, len(regioes))
})

# Linha 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Vendas Mensais por Tipo de Queijo")
    fig, ax = plt.subplots()
    vendas_mensais.set_index('Mês').plot(kind='bar', ax=ax)
    ax.set_ylabel("Unidades Vendidas")
    ax.set_xlabel("Mês")
    ax.set_title("Vendas por Mês")
    st.pyplot(fig)

with col2:
    st.subheader("📈 Receita por Região")
    fig2, ax2 = plt.subplots()
    ax2.pie(receita_regional['Receita (R$ mil)'], labels=receita_regional['Região'], autopct='%1.1f%%', startangle=90)
    ax2.set_title("Distribuição de Receita")
    st.pyplot(fig2)

# Linha 2
col3, col4 = st.columns(2)

with col3:
    st.subheader("📋 Tabela de Estoque")
    st.dataframe(estoque)

with col4:
    st.subheader("📋 Tabela de Receita por Região")
    st.dataframe(receita_regional)

# Linha 3
col5, col6 = st.columns(2)

with col5:
    st.subheader("📉 Evolução de Vendas do Queijo Minas")
    fig3, ax3 = plt.subplots()
    ax3.plot(meses, vendas_mensais['Minas'], marker='o', linestyle='-')
    ax3.set_ylabel("Unidades")
    ax3.set_title("Minas - Tendência de Vendas")
    st.pyplot(fig3)

with col6:
    st.subheader("📍 Dispersão de Vendas x Receita")
    fig4, ax4 = plt.subplots()
    ax4.scatter(receita_regional['Receita (R$ mil)'], np.random.randint(50, 200, len(regioes)))
    ax4.set_xlabel("Receita (R$ mil)")
    ax4.set_ylabel("Volume de Vendas")
    ax4.set_title("Receita vs. Vendas por Região")
    st.pyplot(fig4)
