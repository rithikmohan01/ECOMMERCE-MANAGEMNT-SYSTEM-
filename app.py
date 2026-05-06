import streamlit as st
import mysql.connector

# DATABASE CONNECTION
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ecommerce_system",
    port=3307
)

cursor = conn.cursor()

st.title("E-Commerce Management System")

menu = [
    "Register",
    "View Products",
    "Add to Cart",
    "Rent Product",
    "Exchange Request"
]

choice = st.sidebar.selectbox("Menu", menu)

# REGISTER
if choice == "Register":
    st.subheader("Customer Registration")

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    address = st.text_input("Address")

    if st.button("Register"):
        cursor.execute(
            "INSERT INTO Customers(name, email, phone, address) VALUES (%s, %s, %s, %s)",
            (name, email, phone, address)
        )
        conn.commit()
        st.success("Registration Successful")

# VIEW PRODUCTS
elif choice == "View Products":
    st.subheader("Available Products")

    cursor.execute("SELECT * FROM Products")
    data = cursor.fetchall()

    for row in data:
        st.write(row)

# ADD TO CART
elif choice == "Add to Cart":
    st.subheader("Add Product to Cart")

    customer_id = st.number_input("Customer ID", min_value=1)
    product_id = st.number_input("Product ID", min_value=1)
    quantity = st.number_input("Quantity", min_value=1)

    if st.button("Add"):
        cursor.execute(
            "INSERT INTO Cart(customer_id, product_id, quantity) VALUES (%s, %s, %s)",
            (customer_id, product_id, quantity)
        )
        conn.commit()
        st.success("Added to Cart")

# RENT PRODUCT
elif choice == "Rent Product":
    st.subheader("Rent Product")

    customer_id = st.number_input("Customer ID", min_value=1)
    product_id = st.number_input("Product ID", min_value=1)
    months = st.number_input("Months", min_value=1)

    if st.button("Rent"):
        monthly = 5000
        remaining = monthly * months

        cursor.execute(
            """
            INSERT INTO Rent_Requests
            (customer_id, product_id, rent_months, monthly_amount, remaining_amount, status)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (customer_id, product_id, months, monthly, remaining, 'Active')
        )

        conn.commit()
        st.success("Rent Request Submitted")

# EXCHANGE REQUEST
elif choice == "Exchange Request":
    st.subheader("Exchange Product")

    customer_id = st.number_input("Customer ID", min_value=1)
    old_product = st.text_input("Old Product Name")
    value = st.number_input("Exchange Value", min_value=0)

    if st.button("Submit"):
        cursor.execute(
            """
            INSERT INTO Exchange_Requests
            (customer_id, old_product_name, exchange_value, status)
            VALUES (%s, %s, %s, %s)
            """,
            (customer_id, old_product, value, 'Requested')
        )

        conn.commit()
        st.success("Exchange Request Submitted")