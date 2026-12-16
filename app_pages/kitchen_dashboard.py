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
if not is_authenticated(): st.switch_page("app_pages/login.py")

if orders:
    if get_user_role() == "customer":
        customer_orders = get_customer_orders(st.session_state["user_id"])
        st.subheader("Your Orders")
        st.dataframe(
            [
                {
                    "Order ID": order["order_id"],
                    "Customer": order["username"],
                    "Items": ", ".join(
                        item["name"] for item in json.loads(order["order_items"])
                    ),
                    "Total": f"£{order['total']:.2f}",
                    "Status": order["status"],
                    "Date": order["created_at"],
                }
                for order in customer_orders
            ],
            width="stretch",
            hide_index=True,
        )
    elif get_user_role() == "kitchen":
        st.subheader("All Orders")

        for order in orders:
            with st.container(border=True):
                col1, col2, col3 = st.columns([4, 2, 2.5])

                col1.write(f"**Order #{order['order_id']}**")
                col1.write(f"Customer: {order['username']}")
                col1.write(", ".join(
                    item["name"] for item in json.loads(order["order_items"])
                ))

                col2.write(f"**£{order['total']:.2f}**")
                col2.write(f"Status: {order['status']}")

                if order["status"] != "Done":
                    if col3.button("Mark Done", key=f"done_{order['order_id']}", use_container_width=True):
                        update_order_status(order["order_id"], "Done")
                        st.rerun()
                else:
                    col3.markdown(
                        "<style>[data-testid='stAlertContainer']{justify-content:center}</style>",
                        unsafe_allow_html=True,
                    )
                    col3.success("   Done")
else:
    st.info("🤷 Looks like there are no orders..", width="stretch")

# TO-DO: Rename page to Orders, 
# What information displayed and action possible, depends on user 'role'
# Customer can only see their orders
# Kitchen can see all orders
# add foreign key to users table, with order numbers
