import streamlit as st
import pandas as pd
import os

file_name = "inventory.csv"


def init_file():
    if not os.path.exists(file_name):
        df = pd.DataFrame(columns=["Product", "Price", "Stock"])
        df.to_csv(file_name, index=False)

def load_data():
    return pd.read_csv(file_name)

def save_data(df):
    df.to_csv(file_name, index=False)


st.title("📦 Inventory Management System")

init_file()
df = load_data()

menu = st.sidebar.radio(
    "Menu",
    ["Add Product", "Remove Product", "Search Product",
     "Update Stock", "View Inventory", "Total Inventory Value"]
)


if menu == "Add Product":
    st.subheader("Add Product")

    product = st.text_input("Product Name")
    price = st.number_input("Price", min_value=0.0)
    stock = st.number_input("Stock Quantity", min_value=0)

    if st.button("Add"):
        if product in df["Product"].values:
            st.error("Product already exists!")
        else:
            new_row = pd.DataFrame({
                "Product": [product],
                "Price": [price],
                "Stock": [stock]
            })
            df = pd.concat([df, new_row], ignore_index=True)
            save_data(df)
            st.success("Product added successfully!")


elif menu == "Remove Product":
    st.subheader("Remove Product")

    if not df.empty:
        product = st.selectbox("Select Product", df["Product"])

        if st.button("Remove"):
            df = df[df["Product"] != product]
            save_data(df)
            st.success("Product removed successfully!")
    else:
        st.info("Inventory is empty.")


elif menu == "Search Product":
    st.subheader("Search Product")

    search = st.text_input("Enter product name")

    if st.button("Search"):
        result = df[df["Product"].str.contains(search, case=False, na=False)]
        if not result.empty:
            st.dataframe(result)
        else:
            st.error("Product not found.")


elif menu == "Update Stock":
    st.subheader("Update Stock")

    if not df.empty:
        product = st.selectbox("Select Product", df["Product"])
        new_stock = st.number_input("New Stock Quantity", min_value=0)

        if st.button("Update"):
            df.loc[df["Product"] == product, "Stock"] = new_stock
            save_data(df)
            st.success("Stock updated successfully!")
    else:
        st.info("Inventory is empty.")


elif menu == "View Inventory":
    st.subheader("Current Inventory")

    if df.empty:
        st.info("Inventory is empty.")
    else:
        st.dataframe(df)


elif menu == "Total Inventory Value":
    st.subheader("Total Inventory Value")

    if not df.empty:
        df["Total Value"] = df["Price"] * df["Stock"]
        total_value = df["Total Value"].sum()

        st.dataframe(df)
        st.success(f"Total Inventory Value: ₹ {total_value:.2f}")
    else:
        st.info("Inventory is empty.")
