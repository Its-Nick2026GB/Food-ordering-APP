"""
# Page Setup Component

takes PAGE_INFO from calling page and sets up page.

"""

import streamlit as st


def setup_page(page_info):
    st.set_page_config(
        page_title=page_info["html_title"],
        page_icon=page_info["icon"],
        layout="centered",
    )
