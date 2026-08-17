import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Gold Shop Management System",
    page_icon="💰",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "customers" not in st.session_state:
    st.session_state.customers = []

if "items" not in st.session_state:
    st.session_state.items = []

if "sales" not in st.session_state:
    st.session_state.sales = []

if not st.session_state.logged_in:

    st.title("💰 Gold Shop Management System")
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid username or password.")

else:

    st.sidebar.title("💰 Gold Shop")
    
    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Dashboard",
            "Customers",
            "Jewellery",
            "Gold Rate",
            "Billing",
            "Sales"
        ]
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "Dashboard":

        st.title("🏠 Dashboard")

        total_customers = len(st.session_state.customers)
        total_items = len(st.session_state.items)
        total_sales = len(st.session_state.sales)

        revenue = sum(
            sale["Amount"]
            for sale in st.session_state.sales
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Customers",
            total_customers
        )

        col2.metric(
            "Jewellery Items",
            total_items
        )

        col3.metric(
            "Total Sales",
            total_sales
        )

        col4.metric(
            "Revenue",
            f"₹{revenue:,.2f}"
        )

        st.divider()

        st.subheader("🥇 Current Gold Rates")

        rate_col1, rate_col2, rate_col3 = st.columns(3)

        rate_col1.metric("24K Gold", "₹10,500/g")
        rate_col2.metric("22K Gold", "₹9,625/g")
        rate_col3.metric("18K Gold", "₹7,875/g")

        st.subheader("⚠️ Stock Alerts")

        low_stock = [
            item for item in st.session_state.items
            if item["Stock"] <= 2
        ]

        if low_stock:
            for item in low_stock:
                st.warning(
                    f"{item['Name']} - Only {item['Stock']} left"
                )
        else:
            st.success("All jewellery items have sufficient stock.")

    elif menu == "Customers":

        st.title("👤 Customer Management")

        with st.form("customer_form"):

            name = st.text_input("Customer Name")
            phone = st.text_input("Phone Number")
            email = st.text_input("Email")
            address = st.text_area("Address")

            submit = st.form_submit_button(
                "Add Customer"
            )

            if submit:

                if name and phone and email:

                    customer = {
                        "Name": name,
                        "Phone": phone,
                        "Email": email,
                        "Address": address,
                        "Date": str(date.today())
                    }

                    st.session_state.customers.append(
                        customer
                    )

                    st.success(
                        "Customer added successfully!"
                    )

                else:
                    st.error(
                        "Please fill all required fields."
                    )

        if st.session_state.customers:

            st.subheader("Customer List")

            df = pd.DataFrame(
                st.session_state.customers
            )

            st.dataframe(
                df,
                use_container_width=True
            )

    elif menu == "Jewellery":

        st.title("💍 Jewellery Management")

        with st.form("jewellery_form"):

            name = st.text_input(
                "Jewellery Name"
            )

            category = st.selectbox(
                "Category",
                [
                    "Ring",
                    "Necklace",
                    "Chain",
                    "Bracelet",
                    "Earrings",
                    "Bangle"
                ]
            )

            purity = st.selectbox(
                "Gold Purity",
                [
                    "24K",
                    "22K",
                    "18K"
                ]
            )

            weight = st.number_input(
                "Weight (grams)",
                min_value=0.1,
                step=0.1
            )

            price = st.number_input(
                "Price",
                min_value=0.0,
                step=500.0
            )

            stock = st.number_input(
                "Stock",
                min_value=1,
                step=1
            )

            submit = st.form_submit_button(
                "Add Jewellery"
            )

            if submit:

                if name:

                    item = {
                        "Name": name,
                        "Category": category,
                        "Purity": purity,
                        "Weight": weight,
                        "Price": price,
                        "Stock": stock
                    }

                    st.session_state.items.append(
                        item
                    )

                    st.success(
                        "Jewellery added successfully!"
                    )

                else:
                    st.error(
                        "Enter jewellery name."
                    )

        if st.session_state.items:

            st.subheader("Jewellery Inventory")

            df = pd.DataFrame(
                st.session_state.items
            )

            st.dataframe(
                df,
                use_container_width=True
            )

    elif menu == "Gold Rate":

        st.title("🥇 Gold Rate")

        st.subheader("Today's Gold Rate")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "24K",
            "₹10,500 / gram"
        )

        col2.metric(
            "22K",
            "₹9,625 / gram"
        )

        col3.metric(
            "18K",
            "₹7,875 / gram"
        )

        st.info(
            "Gold rates are displayed per gram."
        )

    elif menu == "Billing":

        st.title("🧾 Billing")

        if not st.session_state.items:

            st.warning(
                "Please add jewellery items first."
            )

        else:

            item_names = [
                item["Name"]
                for item in st.session_state.items
                if item["Stock"] > 0
            ]

            if item_names:

                item_name = st.selectbox(
                    "Select Jewellery",
                    item_names
                )

                selected_item = next(
                    item for item in st.session_state.items
                    if item["Name"] == item_name
                )

                quantity = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=int(
                        selected_item["Stock"]
                    ),
                    step=1
                )

                customer = st.text_input(
                    "Customer Name"
                )

                amount = (
                    selected_item["Price"]
                    * quantity
                )

                st.write(
                    f"Price per item: ₹{selected_item['Price']:,.2f}"
                )

                st.write(
                    f"Quantity: {quantity}"
                )

                st.write(
                    f"Total Amount: ₹{amount:,.2f}"
                )

                if st.button(
                    "Generate Bill"
                ):

                    if customer:

                        sale = {
                            "Customer": customer,
                            "Item": item_name,
                            "Quantity": quantity,
                            "Amount": amount,
                            "Date": str(date.today())
                        }

                        st.session_state.sales.append(
                            sale
                        )

                        selected_item["Stock"] -= quantity

                        st.success(
                            "Bill generated successfully!"
                        )

                        st.balloons()

                    else:
                        st.error(
                            "Enter customer name."
                        )

            else:

                st.warning(
                    "No jewellery available in stock."
                )

    elif menu == "Sales":

        st.title("📊 Sales Records")

        if st.session_state.sales:

            df = pd.DataFrame(
                st.session_state.sales
            )

            st.dataframe(
                df,
                use_container_width=True
            )

            total = sum(
                sale["Amount"]
                for sale in st.session_state.sales
            )

            st.metric(
                "Total Revenue",
                f"₹{total:,.2f}"
            )

        else:

            st.info(
                "No sales recorded yet."
            )