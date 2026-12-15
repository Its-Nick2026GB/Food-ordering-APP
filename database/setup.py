import sqlite3

import streamlit as st

from database.users import SEED_USERS, create_users_table, seed_users


# setup and cache database so it persists while app as active
@st.cache_resource
def setup_db():
    conn = sqlite3.connect("food_ordering.db", check_same_thread=False)
    st.session_state["db"] = conn

    create_users_table()
    seed_users(SEED_USERS)

    return conn
