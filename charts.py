import streamlit as st

from functions import crete_dataframe_units
from mock import VALUE_MONTHS_UNITS


filter_units = ["PR", "RJ", "SP", "RS"]
value_month_units = VALUE_MONTHS_UNITS

df_units = crete_dataframe_units()
print(df_units)

with st.container(border=True):
    units = st.multiselect(
        "Unidades",
        filter_units,
        default=filter_units,
    )
    tab_charts, tab_charts_lines, tab_dataframe = st.tabs(["Gráfico de Linhas", "Gráfico de Barras", "Tabela"])
    tab_charts.line_chart(df_units, x='month', y='value', color='unit')
    tab_charts_lines.bar_chart(df_units, x='month', y='value', color='unit')
    tab_dataframe.dataframe(df_units)

with st.container(border=True):
    st.subheader("Gráfico de Linhas")
    st.line_chart(df_units, x='month', y='value', color='unit')
