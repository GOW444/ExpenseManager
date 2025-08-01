import streamlit as st
import requests
import pandas as pd
import datetime
import time


today = datetime.date.today()

BASE_URL = "http://localhost:8080/api/expenses"

response = requests.get(f"{BASE_URL}/all")

data=response.json()
df=pd.DataFrame(data)

st.title("_:blue[Expense Manager 😎]_")

st.header("All Expenses 💵")
st.dataframe(df.tail())
st.caption("Shows 5 recent results")

st.divider()
t1,t2,t3,t4=st.tabs(["Create","View","Edit","Delete"])

with t1:
    with st.expander(":material/add: _Create new Expense_"):

            price = st.number_input("Enter price:")
            title = st.text_input("Enter title:")
            category = st.text_input("Enter category (optional):")
            date = st.date_input("Enter date:")

            submitted=st.button("Submit")

            if submitted:
                if not (price and title and date):
                    st.info("Enter the required fields")
                else:
                    if category:
                        new_expense = {
                            "price": int(price),
                            "title": title,
                            "date": date.day,
                            "month": date.month,
                            "year": date.year,
                            "category": category
                        }
                    else:
                        new_expense = {
                            "price": int(price),
                            "title": title,
                            "date": date.day,
                            "month": date.month,
                            "year": date.year
                        }

                    try:
                        response = requests.post(f"{BASE_URL}/create", json=new_expense)
                        st.success("Expense Created! ✅")
                        st.write(response.json())
                        time.sleep(5)
                        st.rerun()  # Updated method
                    except Exception as e:
                        st.error(f"Error creating expense: {e}")

with t2:
    st.header(":material/manage_search: View All")
    st.write(":material/refresh: Refresh to see changes ")
    format_option = st.selectbox("Choose download format:", ["CSV","JSON"])

    # Convert based on selection
    if format_option == "CSV":
        file_data = df.to_csv(index=False).encode('utf-8')
        file_name = f"expenses_{today.year}_{today.month:02}.csv"
        mime = "text/csv"


    elif format_option == "JSON":
        file_data = df.to_json(orient='records', indent=2).encode('utf-8')
        file_name = f"expenses_{today.year}_{today.month:02}.json"
        mime = "application/json"

    # Download button
    st.download_button(
        label=f":material/cloud_download: Download as {format_option}",
        data=file_data,
        file_name=file_name,
        mime=mime
    )

    st.dataframe(df)

with t3:
    st.header(":material/edit: Edit Expense")
    expense_id_to_update=st.number_input("Enter Expense ID:")
    expense_id_to_update=int(expense_id_to_update)
    nprice=st.number_input("Enter new price:")
    ntitle=st.text_input("Enter new title:")
    ncategory=st.text_input("Enter new category(optional):")
    ndate=st.date_input("Enter new date:")

    edit=st.button("Edit")
    if edit:
        if not(nprice and ntitle and ndate and expense_id_to_update):
            st.info("Enter the required fields")

        else:
            if ncategory:
                update_expense = {
                    "price": int(nprice),
                    "title": ntitle,
                    "date": ndate.day,
                    "month": ndate.month,
                    "year": ndate.year,
                    "category": ncategory
                }

            else:
                update_expense = {
                    "price": int(nprice),
                    "title": ntitle,
                    "date": ndate.day,
                    "month": ndate.month,
                    "year": ndate.year
                }

            response = requests.put(f"{BASE_URL}/update/{expense_id_to_update}", json=update_expense)

            if response.status_code == 200:
                print("✅ Updated:", response.json())
                st.success(f"✅ Updated: {response.json()}")
                time.sleep(5)
                st.rerun()
            elif response.status_code == 404:
                print("❌ Error:", response.text)
                st.warning(f"❌ Error: {response.text}")
                time.sleep(5)
            else:
                print("⚠️ Unexpected error:", response.status_code, response.text)
                time.sleep(5)

with t4:
    st.header(":material/delete: Delete Expense")
    expense_id_to_delete=st.number_input("Enter Expense ID to delete:")
    expense_id_to_delete=int(expense_id_to_delete)

    deleted=st.button("Delete")
    if deleted:
        response = requests.delete(f"http://localhost:8080/api/expenses/delete/{expense_id_to_delete}")

        if response.status_code == 200:
            print("✅", response.text)
            st.success(f"✅ {response.text}")
            time.sleep(5)
            st.rerun()
        elif response.status_code == 404:
            print("❌", response.text)
            st.warning(f"❌ {response.text}")
        else:
            print("⚠️ Unexpected error:", response.status_code, response.text)

st.divider()
if st.button("📊 Get Analytics"):
    st.switch_page("pages/Analytics.py")


