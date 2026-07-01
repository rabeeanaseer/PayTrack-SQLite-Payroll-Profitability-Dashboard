"""
seed_data.py
------------
Optional helper: populates payroll.db with a few months of realistic
sample data (employees, expenses, revenue) so the dashboard has
something meaningful to show right away.

Run once with:  python seed_data.py
"""

from database import PayrollDB

db = PayrollDB()

employees = [
    ("Ali Khan", "Accountant", "Salary", 85000, 0, "2026-05"),
    ("Sara Ahmed", "Cashier", "Hourly", 15, 160, "2026-05"),
    ("Bilal Nasir", "Sales Associate", "Hourly", 13, 150, "2026-05"),
    ("Ali Khan", "Accountant", "Salary", 85000, 0, "2026-06"),
    ("Sara Ahmed", "Cashier", "Hourly", 15, 168, "2026-06"),
    ("Bilal Nasir", "Sales Associate", "Hourly", 13, 145, "2026-06"),
]

expenses = [
    ("Rent", "Office rent - May", 55000, "2026-05-01"),
    ("Utilities", "Electricity + internet", 14500, "2026-05-06"),
    ("Supplies", "Stationery & packaging", 6200, "2026-05-12"),
    ("Marketing", "Facebook ads", 9000, "2026-05-18"),
    ("Rent", "Office rent - June", 55000, "2026-06-01"),
    ("Utilities", "Electricity + internet", 15200, "2026-06-05"),
    ("Maintenance", "AC servicing", 4000, "2026-06-14"),
    ("Marketing", "Instagram ads", 11000, "2026-06-20"),
]

revenue = [
    ("Product Sales", 280000, "2026-05-15"),
    ("Product Sales", 95000, "2026-05-28"),
    ("Consulting", 40000, "2026-05-30"),
    ("Product Sales", 310000, "2026-06-15"),
    ("Product Sales", 120000, "2026-06-27"),
    ("Consulting", 35000, "2026-06-29"),
]

for e in employees:
    db.add_employee(*e)

for e in expenses:
    db.add_expense(*e)

for r in revenue:
    db.add_revenue(*r)

db.close()
print("Sample data added to payroll.db — launch app.py to see the dashboard populated.")
