import streamlit as st
from database.users import is_authenticated, get_user_role
from database.orders import create_order

def init_basket() -> None:
    # Initialise basket
    if "basket" not in st.session_state:
        st.session_state.basket = []

def get_basket() -> list:
    return st.session_state.basket

def render_basket() -> None:
    # Display basket on bottom of screen    
    st.markdown(
        """
    <style>
    .st-key-sticky_basket {
        //position: fixed;
        //bottom: 0;
        //left: 0;
        //right: 0;
        //width: auto;
        width: 100%
        background-color: white !important;
        color: black;
        border-radius: 4px;
        padding: 10px;
        box-shadow: 10px 10px 10px 10px #2c2b2b45;
        font-weight: 800 !important;
    }
    .st-key-sticky_basket [data-testid="stExpander"] details,
    .st-key-sticky_basket [data-testid="stExpander"] summary,
    .st-key-sticky_basket [data-testid="stExpander"] summary:hover,
    .st-key-sticky_basket [data-testid="stExpander"] summary:focus,
    .st-key-sticky_basket [data-testid="stExpander"] summary:active {
        background-color: white !important;
        color: black !important;
    }
    .st-key-sticky_basket [data-testid="stExpander"] p {
        color: black !important;
    }
    .st-key-order_button button {
        background-color: #28a745;
        color: white;
        border-color: #28a745;
    }
    .st-key-order_button button:hover {
        background-color: #28a745 !important;
        opacity: 0.8 !important;
    }
    [data-testid="stBottom"],
    [data-testid="stBottomBlockContainer"] {
        background: transparent !important;
    }
    .st-key-sticky_basket.st-key-sticky_basket {
        background-color: white !important;
    }
    [data-testid="stBottom"] > div {
        background: transparent !important;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )
    with st.bottom:
        with st.container(key="sticky_basket"):
            # basket info and controls
            with st.container(horizontal="true"):
                # left container
                with st.container(horizontal="true"):
                    # number of items in basket badge
                    basket = get_basket()
                    st.badge(f"{len(basket)} Items", icon=":material/fastfood:", color="primary")
                    # total price of items
                    st.write(f"Total: £{sum(i['price'] for i in basket):.2f}")
                st.space(size="stretch")
                # right container
                with st.container(width="content", horizontal="true"):
                    render_order_button()
                    if st.button("Empty", width="content", type="primary", icon=":material/delete_forever:"):
                        if get_basket():
                            st.session_state["_toast"] = ("Basket emptied", "🗑️")
                        empty_basket()
                        
            # expander to show menu items in basket
            with st.expander("View Basket"):
                for i in basket:
                    st.write(f"{i['name']} - £{i['price']:.2f}")

# adds item to basket, can add duplicates(simpler than using 'quantity' for now)
def add_to_basket(item: dict) -> None:
    basket = get_basket()
    basket.append(item)
    st.rerun(scope="app")

def remove_from_basket(item: dict) -> None:
    basket = get_basket()
    if item in basket:
        basket.remove(item)
        st.rerun(scope="app")

def empty_basket() -> None:
    basket = get_basket()
    basket.clear()
    st.rerun(scope="app")

def order_items() -> None:
    basket = get_basket()

    if not basket:
        st.toast("Your basket is empty", icon="🚨")
        return

    order_total = sum(item["price"] for item in basket)
    user_id = st.session_state["user_id"]

    order_num = create_order(user_id, basket.copy(), order_total)

    basket.clear()

    render_receipt({
        "number": order_num,
        "total": order_total
    })
    

def render_order_button() -> None:
    if st.button(
                "Order", 
                width="content",
                type="secondary",
                icon=":material/shopping_bag:",
                key="order_button"
        ):
        # check if logged in
        if not is_authenticated():
            st.toast("Login before placing order", icon="🚨")
            st.switch_page("app_pages/login.py")

            return
        
        # check if user is a customer
        if not (get_user_role() == "customer"):
            st.toast("Only Customers can order", icon="🚨")
            return
        order_items()


@st.dialog("Order Placed")
def render_receipt(order) -> None:
    st.write(f"order #{order["number"]}")
    st.write(f"cost: £{order["total"]}")
    if st.button("Link to track order", width="content", type="secondary", icon=":material/shopping_bag:"):
        st.switch_page("app_pages/kitchen_dashboard.py")
      
        