import streamlit as st

st.set_page_config(
    page_title="Hecke Power BI Login",
    page_icon=":lock:",
    layout="centered",
    initial_sidebar_state="collapsed",
)
def main():

    with st.container():
        st.title("Login to Hecke Power BI")
        st.markdown(
            """
            Please enter your credentials to access the Hecke Power BI application.
            """
        )
        
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        
        if st.button("Login"):
            if username and password:
                st.success("Login successful!")
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Please enter both username and password.")

if __name__ == "__main__":
    main()