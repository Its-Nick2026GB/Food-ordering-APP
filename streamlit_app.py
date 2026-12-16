import streamlit as st

from database.setup import setup_db
from database.users import SEED_USERS, create_users_table, seed_users
from database.orders import init_orders_table

# Page configuration
st.set_page_config(page_title="Food Delivery App", page_icon="🍔", layout="wide")

# Database initialisation
conn = setup_db()
st.session_state["db"] = conn
create_users_table()
seed_users(SEED_USERS)
init_orders_table()

# Setup App Pages
page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Home", icon=":material/home:"),
        st.Page("app_pages/menu.py", title="Menu", icon=":material/menu_book_2:"),
        st.Page("app_pages/login.py", title="Login / Signup", icon=":material/login:"),
        st.Page(
            "app_pages/kitchen_dashboard.py",
            title="Kitchen Dashboard",
            icon=":material/chef_hat:",
        ),
        st.Page(
            "app_pages/management.py", title="Admin", icon=":material/shield_person:"
        ),
    ]
)

page.run()
