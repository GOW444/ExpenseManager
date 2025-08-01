import requests
BASE_URL = "http://localhost:8080/api/expenses"

new_expense = {
    "price": 150,
    "title": "Biscuits",
    "date": 31,
    "month": 7,
    "year": 2025,
    "category": "Food"
}

response = requests.post(f"{BASE_URL}/create", json=new_expense)
print("Create Expense Response:", response.json())

# 2. Get all expenses
response = requests.get(f"{BASE_URL}/all")
print("All Expenses:", response.json())

