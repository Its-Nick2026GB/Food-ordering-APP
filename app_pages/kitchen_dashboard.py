"""
# Orders Page for food ordering app

Displays customer orders in kitchen dashboard

"""

import streamlit as st
import json
from components.header import render_header
from components.page_setup import setup_page
from database.users import get_user_role, is_authenticated
from database.orders import get_all_orders, get_customer_orders, update_order_status

PAGE_INFO = {
    "html_title": "Kitchen Dashboard",
    "icon": "🧟‍♀️",
    "page_title": "Orders",
    "header_text": "Customer Orders and Kitchen Dashboard",
    "header_image": "assets/images/swedish_chef.jpg",
}


setup_page(PAGE_INFO)
render_header(PAGE_INFO)

orders = get_all_orders()

if orders:
    st.subheader("All Orders")

    st.dataframe(
        [
            {
                "Order ID": order["order_id"],
                "Customer ID": order["user_id"],
                "Items": ", ".join(
                    item["name"] for item in json.loads(order["order_items"])
                ),
                "Total": f"£{order['total']:.2f}",
                "Status": order["status"],
                "Date": order["created_at"],
            }
            for order in orders
        ],
        width="stretch",
        hide_index=True,
    )
else:
    st.info("🤷 Looks like there are no orders..", width="stretch")

# TO-DO: Rename page to Orders, 
# What information displayed and action possible, depends on user 'role'
# Customer can only see their orders
# Kitchen can see all orders
# add foreign key to users table, with order numbers
