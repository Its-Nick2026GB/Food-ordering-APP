import streamlit as st

from components.header import render_header
from components.page_setup import setup_page
from database.users import (
    authenticate_user,
    get_user_role,
    is_authenticated,
    logout_user,
    user_exists,
    add_user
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
# Helper functions
def register_new_user(user: dict) -> bool:
    if is_authenticated(): 
        st.error("Cannot register new user when logged in") 
        return False

    if user_exists(user["username"]): 
        st.error("Username taken")
        return False

    add_user(user["username"], user["email"], user["password"])
    authenticate_user(user["username"], user["password"])
    return True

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

            with st.form("register_form"):
                username = st.text_input("Username", key="register_username")
                new_email = st.text_input("Email address", key="register_email")

                new_password = st.text_input(
                    "Create password",
                    type="password",
                    key="register_password",
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    key="confirm_password",
                )

                submitted = st.form_submit_button("Register")

            if submitted:
                if new_password != confirm_password:
                    st.error("Passwords do not match. Please try again.")
                elif not all([username, new_email, new_password]):
                    st.error("Please complete all fields.")
                else:
                    user = {
                        "username": username,
                        "email": new_email,
                        "password": new_password,
                    }

                    if register_new_user(user):
                        st.success("Account created successfully!")
                        st.rerun()