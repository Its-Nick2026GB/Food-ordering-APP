
import streamlit as st
from components.page_setup import setup_page
from components.header import render_header


# left, center, right = st.columns([1, 2, 1])
PAGE_INFO = {
    "html_title": "The Slaugh - Login/Register",
    "icon": "🧟‍♀️",
    "page_title": "Welcome to Our Food Ordering App",
    "header_text": "Please log in or create an account to continue.",
    "header_image": ""
}

st.markdown("""
<style>
div[data-testid="stLayoutWrapper"] {
    margin-inline: auto;
}
</style>
""", unsafe_allow_html=True)

with st.container(width=400, horizontal_alignment="center"):
    setup_page(PAGE_INFO)
    render_header(PAGE_INFO)
    # st.title("Welcome to Our Food Ordering App")
    # st.write("Please log in or create an account to continue.")

    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        st.subheader("Login")
        email = st.text_input("Email address", key="login_email")
        password = st.text_input(
            "Password", type="password", key="login_password"
        )
        st.button("Login", key="login_button")

    with register_tab:
        st.subheader("Create an Account")
        name = st.text_input("Full name", key="register_name")
        new_email = st.text_input("Email address", key="register_email")
        new_password = st.text_input(
            "Create password", type="password", key="register_password"
        )
        confirm_password = st.text_input(
            "Confirm password", type="password", key="confirm_password"
        )
        st.button("Register", key="register_button")

