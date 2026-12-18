import streamlit as st
import requests

st.set_page_config(
    page_title="Restaurant Management System",
    page_icon="🍽️",
    layout="wide"
)

url = "http://127.0.0.1:8000"

st.title("🍽️ Restaurant Management System")

menu = st.sidebar.selectbox(
    "Choose Your Operation",
    [
        "📋 View Menu",
        "➕ Add Item",
        "✏️ Update Item",
        "🗑️ Delete Item"
    ]
)

# ====================================
# View Menu
# ====================================

if menu == "📋 View Menu":

    st.subheader("Restaurant Menu")

    items = requests.get(f"{url}/Restaurant_Management_System").json()

    st.table(items)

# ====================================
# Add Item
# ====================================

elif menu == "➕ Add Item":

    st.subheader("Add New Menu Item")

    col1, col2 = st.columns(2)

    with col1:

        item_id = st.number_input("Item ID", min_value=1)

        item_name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            ["Starter", "Main Course", "Dessert", "Beverage"]
        )

    with col2:

        price = st.number_input(
            "Price",
            min_value=0.0,
            step=10.0
        )

        availability = st.selectbox(
            "Availability",
            ["Available", "Not Available"]
        )

    if st.button("Add Item"):

        requests.post(
            f"{url}/Restaurant_Management_System",
            json={
                "Item_ID": item_id,
                "Item_Name": item_name,
                "Category": category,
                "Price": price,
                "Availability": availability
            }
        )

        st.success("Menu Item Added Successfully")

# ====================================
# Update Item
# ====================================

elif menu == "✏️ Update Item":

    st.subheader("Update Menu Item")

    col1, col2 = st.columns(2)

    with col1:

        item_id = st.number_input(
            "Item ID",
            min_value=1,
            key="uid"
        )

        item_name = st.text_input(
            "Item Name",
            key="uname"
        )

        category = st.selectbox(
            "Category",
            ["Starter", "Main Course", "Dessert", "Beverage"],
            key="ucat"
        )

    with col2:

        price = st.number_input(
            "Price",
            min_value=0.0,
            step=10.0,
            key="uprice"
        )

        availability = st.selectbox(
            "Availability",
            ["Available", "Not Available"],
            key="uavail"
        )

    if st.button("Update Item"):

        requests.put(
            f"{url}/Restaurant_Management_System/{item_id}",
            json={
                "Item_ID": item_id,
                "Item_Name": item_name,
                "Category": category,
                "Price": price,
                "Availability": availability
            }
        )

        st.success("Menu Item Updated Successfully")

# ====================================
# Delete Item
# ====================================

elif menu == "🗑️ Delete Item":

    st.subheader("Delete Menu Item")

    item_id = st.number_input(
        "Item ID",
        min_value=1,
        key="delete"
    )

    if st.button("Delete Item"):

        requests.delete(
            f"{url}/Restaurant_Management_System/{item_id}"
        )

        st.success("Menu Item Deleted Successfully")          (app.py)