import streamlit as st

st.set_page_config(
    page_title="Hecke Power BI",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="expanded",
)   



pages = [
    {"name": "Financeiro", "path": "pages/financeiro/financeiro.py", "icon": ":material/person_add:"},
    {"name": "Comercial", "path": "pages/comercial/comercial.py", "icon": ":material/healing:"},
]

pg = st.navigation(
    [st.Page(page["path"], title=page["name"], icon=page["icon"]) for page in pages],
)

with st.container():
    st.title("Hecke Power BI")
    st.markdown(
        """
        Data visualization and business intelligence tool for Hecke.
        """
    )
    pg.run()