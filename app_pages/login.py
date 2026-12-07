
import streamlit as st

left, center, right = st.columns([1, 2, 1])

with center:
    with st.container(width=400):
        st.title("Welcome to Our Food Ordering App")
        st.write("Please log in or create an account to continue.")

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

