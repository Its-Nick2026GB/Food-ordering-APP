import streamlit as st
import sqlite3
import json

def get_db():
    """
    Get database connection from session state (initialised in streamlit_app.py)

    Returns:
        sqlite3.Connection: Database connection.
    """
    conn = st.session_state["db"]
    return conn

def init_orders_table() -> None:
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            order_items TEXT NOT NULL,
            total REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    conn.commit()


def create_order(user_id: int, items: list, total: float) -> int:
    conn = get_db()
    cursor = conn.execute(
        """
        INSERT INTO orders (user_id, order_items, total)
        VALUES (?, ?, ?)
        """,
        (user_id, json.dumps(items), total),
    )
    conn.commit()
    return cursor.lastrowid


def get_customer_orders(user_id: int) -> list:
    conn = get_db()
    cursor = conn.execute("""
        SELECT orders.*, users.username
        FROM orders
        JOIN users ON orders.user_id = users.id
        WHERE orders.user_id = ?
        ORDER BY orders.created_at DESC
    """, (user_id,))
    orders = cursor.fetchall()
    return [dict(order) for order in orders]


def get_all_orders() -> list:
    conn = get_db()
    cursor = conn.execute("""
    SELECT orders.*, users.username
        FROM orders
        JOIN users ON orders.user_id = users.id
        ORDER BY orders.created_at DESC
    """)
    orders = cursor.fetchall()
    return [dict(order) for order in orders]


def update_order_status(order_id: int, status: str) -> None:
    conn = get_db()
    conn.execute(
        "UPDATE orders SET status = ? WHERE order_id = ?",
        (status, order_id),
    )
    conn.commit()
