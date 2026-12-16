"""
# Orders Page for food ordering app

Displays customer orders in kitchen dashboard

"""

import streamlit as st

from components.header import render_header
from components.page_setup import setup_page

PAGE_INFO = {
    "html_title": "Kitchen Dashboard",
    "icon": "🧟‍♀️",
    "page_title": "Orders",
    "header_text": "Orders will appear here \n \n Mark 'in-progress' or 'done'. (And dont screw it up, or you're fired!)",
    "header_image": "assets/images/swedish_chef.jpg",
}


setup_page(PAGE_INFO)
render_header(PAGE_INFO)

st.info("🤷 Looks like there are no orders..", width="stretch")

# TO-DO: Rename page to Orders, 
# What information displayed and action possible, depends on user 'role'
# Customer can only see their orders
# Kitchen can see all orders
# add foreign key to users table, with order numbers
