import streamlit as st
import requests
import pandas as pd
import datetime
import calendar

#Getting all data

BASE_URL = "http://localhost:8080/api/expenses"
response = requests.get(f"{BASE_URL}/all")
data=response.json()
df=pd.DataFrame(data)
#st.dataframe(df)

#Getting current month data
today = datetime.date.today()
curr_day=today.day
curr_month = today.month
curr_year = today.year
st.header(f"{curr_day}/{curr_month}/{curr_year} 📆")
st.subheader("Current Month Data ")
filtered_df=(df[(df["month"]==curr_month) & (df["year"]==curr_year)])
st.dataframe(filtered_df)

tab1,tab2=st.tabs(["This Month Stats","Current Year Stats"])
with tab1:
    #Current month analytics
    col1,col2=st.columns(2)
    with col1:
        with st.container(border=True):
            st.write("💰 Total expense this month :material/currency_rupee: ",filtered_df["price"].sum())
    with col2:
        with st.container(border=True):
            st.write("💰 Average price :material/currency_rupee: ",round(filtered_df["price"].mean(),2))
    st.subheader("Expense variation this month 📈")
    filtered_df.set_index("title", inplace=True)
    st.line_chart(filtered_df["price"])

with tab2:
    #Current year analytics
    new_df=df[df["year"]==curr_year]

    monthly_sum = new_df.groupby("month")["price"].sum()
    monthly_sum = monthly_sum.reindex(range(1, 13), fill_value=0)

    month_order = list(calendar.month_abbr)[1:]
    monthly_df = pd.DataFrame({"Month": range(1, 13), "Total Expense": monthly_sum.values})
    monthly_df.set_index("Month", inplace=True)
    monthly_df.index = [calendar.month_abbr[m] for m in monthly_df.index]

    monthly_df.index = pd.CategoricalIndex(
        monthly_df.index, categories=month_order, ordered=True
    )

    # Sort to ensure correct month order
    monthly_df.sort_index(inplace=True)

    c1,c2=st.columns(2)
    with c1:
        with st.container(border=True):
            st.write("💰 Total expense this year :material/currency_rupee: ",new_df["price"].sum())
    with c2:
        with st.container(border=True):
            st.write("💰 Average price :material/currency_rupee: ",round(new_df["price"].mean(),2))

    st.subheader("Expense variation this year 📈")

    st.bar_chart(monthly_df["Total Expense"])

if st.button(":material/arrow_back_ios: Back"):
    st.switch_page("ExpenseManager.py")
