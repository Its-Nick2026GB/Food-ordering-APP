"""
# Menu for food ordering app

Displays food items from database and their prices
Allows users to add food to basket and order

"""

import streamlit as st
from components.page_setup import setup_page
from components.header import render_header


PAGE_INFO = {
    "html_title": "The Slaugh - Menu",
    "icon": "🧟‍♀️",
    "page_title": "Our Menu:",
    "header_text": "Just pick something, and order, or \'no soup for you!\'",
    "header_image": "assets/images/angry_soup_guy.jpg"
}


setup_page(PAGE_INFO)
render_header(PAGE_INFO)