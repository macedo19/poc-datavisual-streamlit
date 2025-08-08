import streamlit as st

session_state = st.session_state


if 'logged_in' not in session_state:
    session_state.logged_in = False

login_page = st.Page("pages/login/login.py", title="Login Page", icon=":material/login:")
home_page = st.Page("pages/home/home.py")
if session_state.logged_in:
    pg = st.navigation([home_page])
else:
    pg =st.navigation([login_page])
  # Refresh to show the login page

pg.run()