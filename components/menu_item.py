import streamlit as st
from components.basket import add_to_basket, remove_from_basket, get_basket

@st.fragment
def render_menu_item(item: dict) -> None:
    """
    Render an individual menu item as a Streamlit container component.

    Args:
        item (dict): Dictionary containing the menu item's details:
            id (int): Unique menu item identifier.
            name (str): Menu item name.
            desc (str): Menu item description.
            price (float): Menu item price.
            stock_qty (int): Available stock quantity.
            image (str): Path to the menu item's image file.

    Returns:
        None
    """
    basket = get_basket()
    with st.container(border=True, key=f"menu_item_{item['id']}"):
        st.image(item["image"], width="stretch")
        st.subheader(item["name"])
        st.write(item["desc"])
        st.write(f"£{item['price']:.2f}")

        # Initialise quantity
        key = f"quantity_{item['id']}"
        if key not in st.session_state:
            st.session_state[key] = 0

        with st.container(horizontal=True, vertical_alignment="center"):
            if st.button("➖", key=f"minus_{item['id']}"):
                if st.session_state[key] > 0:
                    st.session_state["_toast"] = (f"{item['name']} removed from basket", "❌")
                decrement(key, item)

            st.space("stretch")

            with st.container(key=f"menu_item_qty_{item['id']}", width="content"):
                basket = get_basket()
                quantity = sum(1 for basket_item in basket if basket_item["id"] == item["id"])
                st.write(quantity)

            st.space("stretch")

            if st.button("➕", key=f"plus_{item['id']}"):
                st.session_state["_toast"] = (f"{item['name']} added to basket", "🥡")
                increment(key, item)
                

def decrement(key, item):
    st.session_state[key] = max(0, st.session_state[key] - 1)
    remove_from_basket(item)

def increment(key, item):
    st.session_state[key] += 1
    add_to_basket(item)
       
# components/menu_item.py
MENU_ITEM_CSS = """
<style>
[class*="st-key-menu_item_qty_"] p { font-size: 1.5em !important; }
div[class*="st-key-menu_item_"]:not([class*="st-key-menu_item_qty_"]) {
    box-sizing: border-box;
    //width: 100%;
    //max-width: 350px;
    //min-width: 280px;
}
div[class*="st-key-menu_item_"] img {
    width: 100%;
    height: 220px;
    object-fit: cover;
}
</style>
"""

def inject_menu_item_css() -> None:
    st.markdown(MENU_ITEM_CSS, unsafe_allow_html=True)    