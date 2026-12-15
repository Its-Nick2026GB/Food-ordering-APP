import hmac
import os
from hashlib import pbkdf2_hmac

import streamlit as st

# Variables

ALLOWED_ROLES = frozenset({"customer", "admin", "kitchen"})

# Seed users for demo.
SEED_USERS = (
    {
        "username": "Manager",
        "email": "mrkrabs@example.com",
        "password": "number1Boss",
        "role": "admin",
    },
    {
        "username": "Chef",
        "email": "kitchen@example.com",
        "password": "imready",
        "role": "kitchen",
    },
    {
        "username": "Patrick-Star",
        "email": "pstar1999@example.com",
        "password": "spongebob",
        "role": "customer",
    },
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


def hash_password(password, salt: bytes | None = None):
    """
    Hash a password using PBKDF2-HMAC-SHA256.

    Args:
        password (str): Plaintext password to hash.
        salt (bytes): optional salt.

    Returns:
        tuple: Random salt and resulting password hash.
    """
    if salt is None:
        salt = os.urandom(16)

    password_hash = pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 300000)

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
    conn.execute(
        """
        INSERT INTO users (username, email, password_salt, password_hash, role)
        VALUES (?, ?, ?, ?, ?)
    """,
        (username, email, salt, password_hash, role),
    )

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


def verify_password(username: str, password: str) -> bool:
    """
    Verifies supplied credentials against database.

    Args:
        username (str): username supplied by user.
        password (str): userland supplied by user.

    Returns:
        bool: True if hashed passwords match user in db, otherwise False.
    """
    if not user_exists(username):
        return False

    conn = get_db()

    # get stored salt and hash for that username
    result = conn.execute(
        "SELECT password_salt, password_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    salt, stored_hash = result

    new_hash = hash_password(password, salt)

    return hmac.compare_digest(new_hash[1], stored_hash)


def get_user(username: str):
    conn = get_db()

    result = conn.execute(
        "SELECT id, username, email, role FROM users WHERE username = ?", (username,)
    ).fetchone()

    return result


def authenticate_user(username: str, password: str) -> bool:
    """
    Takes user supplied inputs, checks against db, and logs them in

    Args:
        username (str): user supplied username.
        password (str): user supplied password.

    Returns:
        bool: True if authenticated and logged in, otherwise False
    """
    if not verify_password(username, password):
        return False
    login_user(get_user(username))
    return True


def login_user(user: tuple) -> None:
    user_id, username, _email, role = user

    st.session_state["authenticated"] = True
    st.session_state["user_id"] = user_id
    st.session_state["username"] = username
    st.session_state["role"] = role


def logout_user() -> None:
    st.session_state["authenticated"] = False
    st.session_state.pop("user_id", None)
    st.session_state.pop("username", None)
    st.session_state.pop("role", None)


def is_authenticated() -> bool:
    return st.session_state.get("authenticated", False)


def get_user_role() -> str | None:
    return st.session_state.get("role")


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
