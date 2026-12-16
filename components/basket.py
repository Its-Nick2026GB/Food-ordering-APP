import streamlit as st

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
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        width: 100%;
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
    </style>
    """,
        unsafe_allow_html=True,
    )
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
            with st.container(width="content"):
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
    # toast sucess! ordered items
    # display order number
    # popover with reciept, and link to orders page

    empty_basket()