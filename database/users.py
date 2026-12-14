import streamlit as st
from hashlib import pbkdf2_hmac
import os

# Variables

ALLOWED_ROLES = frozenset({"customer", "admin", "kitchen"})

# Seed users for demo. 
SEED_USERS = (
    {"username":"Manager", "email": "mrkrabs@example.com", "password": "number1Boss", "role": "admin"},
    {"username":"Kitchen", "email": "kitchen@example.com", "password": "imready", "role": "kitchen"},
    {"username":"Patrick-Star", "email": "pstar1999@example.com", "password": "spongebob", "role": "customer"},

)

# Functions

def get_db():
    """
    Get database connection from session state (initialised in streamlit_app.py)
    
    Returns:
        sqlite3.Connection: Database connection.
    """
    conn = st.session_state["db"]
    return conn


def create_users_table():
    """
    Creates 'users' table on database initialised in streamlit_app.py
    """
    conn = get_db()
    # Make table using SQL
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
    """)
    conn.commit()

def hash_password(password):
    """
    Hash a password using PBKDF2-HMAC-SHA256.

    Args:
        password (str): Plaintext password to hash.

    Returns:
        tuple: Random salt and resulting password hash.
    """
    salt = os.urandom(16)

    password_hash = pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        300000
    )

    return salt, password_hash

def add_user(username: str, email: str, password: str, role: str = "customer") -> None:
    """
    Add a new user to 'users' table.

    Args: 
        username (str): Username.
        email (str): Email address. 
        password (str): Plaintext password (hashed before storing).
        role (str): User role (customer, admin, kitchen).
            Defaults to "customer".
    """
    # make sure user does not already exist
    if user_exists(username):
        raise ValueError("Username already exists")
    # make sure valid role
    if role not in ALLOWED_ROLES:
        raise ValueError("Invalid user role")
    
    conn = get_db()
    # get new salt and create password_hash, unpack into local variables
    salt, password_hash = hash_password(password)

    # add new user to table, using prepared statement to prevent SQL-injection
    conn.execute("""
        INSERT INTO users (username, email, password_salt, password_hash, role)
        VALUES (?, ?, ?, ?, ?)
    """, (username, email, salt, password_hash, role))

    conn.commit()       

def user_exists(username: str) -> bool:
    """
    Check whether username already exist on 'users' table.

    Args: 
        username (str): Username to check.

    Returns: 
        bool: True means it exists, False means it doesn't.
    """
    conn = get_db()
    # get row from db where username matches
    result = conn.execute(
        "SELECT 1 FROM users WHERE username = ?", (username,)
    ).fetchone()
    
    return result is not None

def seed_users(users: tuple) -> None:
    """
    Seed the database with predefined users.

    Args:
        users (tuple): Tuple containing user dictionaries.
    """
    # loop though users, and 
    for user in users:
        # check if user exist before trying to add it
        if not user_exists(user["username"]):
            # unpack dict in function parameter
            add_user(**user)
        