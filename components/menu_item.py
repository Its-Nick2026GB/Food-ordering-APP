import streamlit as st

# fix small text in item qty
st.markdown(
    """
<style>
[class*="st-key-menu_item_qty_"] p{
    font-size: 1.5em !important;
}
</style>
""",
    unsafe_allow_html=True,
)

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
    with st.container(border=True):
        st.image(item["image"])
        st.subheader(item["name"])
        st.write(item["desc"])
        st.write(f"£{item['price']:.2f}")

        # Initialise quantity
        key = f"quantity_{item['id']}"
        if key not in st.session_state:
            st.session_state[key] = 0

        col_minus, col_qty, col_plus = st.columns([1, 1, 1])

        with col_minus:
            if st.button("➖", key=f"minus_{item['id']}"):
                decrement(key)
                # fixes unresponsive button
                st.rerun(scope="fragment")

        with col_qty:
            with st.container(key=f"menu_item_qty_{item['id']}"):
                st.write(st.session_state[key])

        with col_plus:
            if st.button("➕", key=f"plus_{item['id']}"):
                increment(key)
                # fixes unresponsive button
                st.rerun(scope="fragment")

def decrement(key):
    st.session_state[key] = max(0, st.session_state[key] - 1)

def increment(key):
    st.session_state[key] += 1
       
    