import streamlit as st

from components.header import render_header
from components.page_setup import setup_page
from database.users import (
    authenticate_user,
    get_user_role,
    is_authenticated,
    logout_user,
)

# Page info for setup
PAGE_INFO = {
    "html_title": "The Slaugh - Login/Register",
    "icon": "🧟‍♀️",
    "page_title": "Welcome to Our Food Ordering App",
    "header_text": "Please log in or create an account to continue.",
    "header_image": "",
}

# Custom CSS to Fix layout issue

st.markdown(
    """
<style>
div[data-testid="stLayoutWrapper"] {
    margin-inline: auto;
}
</style>
""",
    unsafe_allow_html=True,
)

# Variables
ROLE_ICONS = {
    "admin": ":material/admin_panel_settings:",
    "kitchen": ":material/skillet:",
    "customer": ":material/person:",
}

# Login Page
with st.container(width=400, horizontal_alignment="center"):
    setup_page(PAGE_INFO)
    if not is_authenticated():
        render_header(PAGE_INFO)

    if is_authenticated():
        role = get_user_role()
        icon = ROLE_ICONS.get(role, ":material/person:")
        # welcome message & logout button
        st.subheader(f"Hello, {st.session_state['username']}!", text_alignment="center")
        st.badge(f"{ROLE_ICONS.get(role)} {role.capitalize()}", color="violet")
        if st.button("Logout", type="primary"):
            logout_user()
            st.rerun()
        st.stop()

    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        st.subheader("Login")
        with st.form("login_form"):
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            submitted = st.form_submit_button("Login")

        if submitted:
            if not authenticate_user(username, password):
                st.error("Login failed. Please try again.")
            else:
                st.rerun()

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
        # check password inputs match
        if st.button("Register", key="register_button"):
            if new_password == confirm_password:
                st.success("Passwords match! Registration can continue.")
            else:
                st.error("Passwords do not match. Please try again.")
