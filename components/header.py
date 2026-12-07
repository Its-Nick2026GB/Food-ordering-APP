"""
# Page Header Component

takes PAGE_INFO from calling page and outputs a header.

"""

import streamlit as st

def render_header(page_info):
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
