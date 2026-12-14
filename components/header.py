"""
# Page Header Component

takes PAGE_INFO from calling page and outputs a header.

"""

import streamlit as st
from database.users import is_authenticated, get_user_role, logout_user

def render_header(page_info):
    ROLE_ICONS = {
        "admin": ":material/admin_panel_settings:",
        "kitchen": ":material/skillet:",
        "customer": ":material/person:"
    }
    # User login/logout
    if page_info["html_title"] != "The Slaugh - Login/Register":
        with st.container(horizontal=True):
            st.space("stretch")
            if is_authenticated():
                # get role and icon
                role = get_user_role()
                icon = ROLE_ICONS.get(role, ":material/person:")
                # welcome message & logout button
                st.write(f"Hello, {st.session_state['username']}!")
                st.badge(f"{ROLE_ICONS.get(role)} {role.capitalize()}", color="violet")
                if st.button("Logout", type="primary"):
                    logout_user()
                    st.rerun()
            else: 
                # login button
                if st.button("Login", type="secondary"):
                    st.switch_page("app_pages/login.py")

    # Application title
    st.title(page_info["page_title"], text_alignment="center", width="stretch")

    # Main content
    st.text(page_info["header_text"], text_alignment="center", width="stretch" )
    header_img = page_info.get("header_image")
    # if we added a page header image, display it
    if (header_img):
        # col1, col2, col3 = st.columns([1, 2, 1])
        # with col2:
        with st.container(horizontal_alignment="center"):
            st.image(header_img, width=600)
