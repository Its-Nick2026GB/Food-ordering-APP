import streamlit as st

from database.users import get_db


def show_users():
    conn = get_db()

    users = conn.execute("""
        SELECT id, username, email, role
        FROM users
    """).fetchall()

    st.write(users)


show_users()
