import requests

BASE_URL = "http://localhost:8080/api/expenses"

# 1. Create a new expense
new_expense = {
    "price": 500,
    "title": "Groceries",
    "date": 30,
    "month": 7,
    "year": 2024,
    "category": "Food"
}

response = requests.post(f"{BASE_URL}/create", json=new_expense)
print("Create Expense Response:", response.json())

# 2. Get all expenses
response = requests.get(f"{BASE_URL}/all")
print("All Expenses:", response.json())

# 3. Get expenses by month
response = requests.get(f"{BASE_URL}/month", params={"month": 7})
print("Expenses for Month 7:", response.json())

# 4. Get expenses by year
response = requests.get(f"{BASE_URL}/year", params={"year": 2025})
print("Expenses for Year 2025:", response.json())

# 5. Update an expense (change the ID below as per your DB)
BASE_URL = "http://localhost:8080/api/expenses"
expense_id = 999  # a non-existent ID
updated_data = {
    "price": 1000,
    "title": "Updated Expense",
    "date": 28,
    "month": 7,
    "year": 2025,
    "category": "Test"
}

response = requests.put(f"{BASE_URL}/update/{expense_id}", json=updated_data)

if response.status_code == 200:
    print("✅ Updated:", response.json())
elif response.status_code == 404:
    print("❌ Error:", response.text)
else:
    print("⚠️ Unexpected error:", response.status_code, response.text)

# 6. Delete an expense (change the ID below as per your DB)

expense_id = 999  # a non-existent ID
response = requests.delete(f"http://localhost:8080/api/expenses/delete/{expense_id}")

if response.status_code == 200:
    print("✅", response.text)
elif response.status_code == 404:
    print("❌", response.text)
else:
    print("⚠️ Unexpected error:", response.status_code, response.text)