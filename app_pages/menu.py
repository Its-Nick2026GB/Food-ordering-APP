"""
# Menu for food ordering app

Displays food items from database and their prices
Allows users to add food to basket and order

"""
import streamlit as st
from components.header import render_header
from components.page_setup import setup_page
from components.menu_item import render_menu_item

# Page setup
PAGE_INFO = {
    "html_title": "The Slaugh - Menu",
    "icon": "🧟‍♀️",
    "page_title": "Our Menu:",
    "header_text": "Cooked using quality fresh ingredients everyday!",
    "header_image": "",
}

setup_page(PAGE_INFO)
render_header(PAGE_INFO)

# hardcoded menu items for testing

menu_items = (
    {"id": 1, "name": "Burger", "desc": "100% Angus beef, with tomato, lettuce, and red onion on a toasted sesame bun", "price": 6.00, "stock_qty": 130, "image": "assets/images/menu/angus-burger.jpg"},
    {"id": 2, "name": "Pizza", "desc": "48hr fermented sourdough, buffalo mozarella pizza, with fresh basil and Italian cherry tomatoes", "price": 20.00, "stock_qty": 35, "image": "assets/images/menu/pizza.jpg"},
    {"id": 3, "name": "Dumplings", "desc": "4 x Sichuan Dumplings in Spicy Sauce, filled with pork, spring onions and fresh cepes mushrooms", "price": 10, "stock_qty": 230, "image": "assets/images/menu/dumplings.jpg"},
    {"id": 4, "name": "Wrap", "desc": "Mexican BBQ Chicken burrito, with lettuce, beans, spices, lime, and cilantro, finished on the grill", "price": 7.00, "stock_qty": 50, "image": "assets/images/menu/burrito.jpg"},
    {"id": 5, "name": "Coke", "desc": "Large cold Coca-Cola, served in a glass with ice and sliced lemon", "price": 3.00, "stock_qty": 500, "image": "assets/images/menu/coke.jpg"},
)
# Page content

# render menu items
for item in menu_items:
    render_menu_item(item)

# spacer for sticky basket element, (so it does not cover menu items)



# col1, col2, col3 = st.columns(3)