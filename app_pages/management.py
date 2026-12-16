import streamlit as st

from database.users import get_db, is_authenticated, get_user_role


def show_users():
    if not is_authenticated() or get_user_role() != "admin":
        st.error("Access denied. Manager access required.")
        return

    conn = get_db()

    users = conn.execute("""
        SELECT id, username, email, role
        FROM users
        ORDER BY id
    """).fetchall()

    st.subheader("User Management")

    if not users:
        st.info("No users found.")
        return

    for user in users:
        col1, col2, col3, col4, col5 = st.columns([1, 2, 3, 1, 1])

        col1.write(user["id"])
        col2.write(user["username"])
        col3.write(user["email"])
        col4.write(user["role"])

        if col5.button("Delete", key=f"delete_{user['id']}", type="secondary"):
            if user["role"] == "admin":
                st.error("Cannot delete a manager account.")
            if user["role"] == "kitchen":
                st.error("Cannot delete a Kitchen account.")
            else:
                conn.execute("DELETE FROM users WHERE id = ?", (user["id"],))
                conn.commit()
                st.toast(f"Deleted {user['username']}", icon="🗑️")
                st.rerun()


show_users()