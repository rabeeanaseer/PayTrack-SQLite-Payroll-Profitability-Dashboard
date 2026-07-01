"""
database.py
------------
Handles all interaction with the local SQLite database for the
Payroll Management System: schema creation, CRUD operations, and
the SQL queries used to calculate wages, expenses, revenue and
net profit.

Keeping every SQL statement in one place (this file) means the
GUI layer (app.py) never has to know any SQL — it just calls
plain Python methods.
"""

import sqlite3
from datetime import datetime

DB_NAME = "payroll.db"


class PayrollDB:
    def __init__(self, db_path: str = DB_NAME):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.create_tables()

    # ------------------------------------------------------------------
    # SCHEMA
    # ------------------------------------------------------------------
    def create_tables(self):
        cur = self.conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                position    TEXT,
                pay_type    TEXT NOT NULL CHECK(pay_type IN ('Hourly', 'Salary')),
                rate        REAL NOT NULL,          -- $/hour if Hourly, $/period if Salary
                hours       REAL DEFAULT 0,          -- only used for Hourly staff
                pay_month   TEXT NOT NULL            -- format: 'YYYY-MM'
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                category    TEXT NOT NULL,
                description TEXT,
                amount      REAL NOT NULL,
                exp_date    TEXT NOT NULL            -- format: 'YYYY-MM-DD'
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS revenue (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                source      TEXT NOT NULL,
                amount      REAL NOT NULL,
                rev_date    TEXT NOT NULL            -- format: 'YYYY-MM-DD'
            )
        """)
        self.conn.commit()

    # ------------------------------------------------------------------
    # EMPLOYEES
    # ------------------------------------------------------------------
    def add_employee(self, name, position, pay_type, rate, hours, pay_month):
        self.conn.execute(
            "INSERT INTO employees (name, position, pay_type, rate, hours, pay_month) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (name, position, pay_type, rate, hours, pay_month),
        )
        self.conn.commit()

    def get_employees(self):
        cur = self.conn.execute("""
            SELECT id, name, position, pay_type, rate, hours, pay_month,
                   CASE WHEN pay_type = 'Hourly' THEN rate * hours ELSE rate END AS gross_pay
            FROM employees
            ORDER BY pay_month DESC, name ASC
        """)
        return cur.fetchall()

    def delete_employee(self, emp_id):
        self.conn.execute("DELETE FROM employees WHERE id = ?", (emp_id,))
        self.conn.commit()

    # ------------------------------------------------------------------
    # EXPENSES
    # ------------------------------------------------------------------
    def add_expense(self, category, description, amount, exp_date):
        self.conn.execute(
            "INSERT INTO expenses (category, description, amount, exp_date) VALUES (?, ?, ?, ?)",
            (category, description, amount, exp_date),
        )
        self.conn.commit()

    def get_expenses(self):
        cur = self.conn.execute("SELECT * FROM expenses ORDER BY exp_date DESC")
        return cur.fetchall()

    def delete_expense(self, exp_id):
        self.conn.execute("DELETE FROM expenses WHERE id = ?", (exp_id,))
        self.conn.commit()

    # ------------------------------------------------------------------
    # REVENUE
    # ------------------------------------------------------------------
    def add_revenue(self, source, amount, rev_date):
        self.conn.execute(
            "INSERT INTO revenue (source, amount, rev_date) VALUES (?, ?, ?)",
            (source, amount, rev_date),
        )
        self.conn.commit()

    def get_revenue(self):
        cur = self.conn.execute("SELECT * FROM revenue ORDER BY rev_date DESC")
        return cur.fetchall()

    def delete_revenue(self, rev_id):
        self.conn.execute("DELETE FROM revenue WHERE id = ?", (rev_id,))
        self.conn.commit()

    # ------------------------------------------------------------------
    # ANALYTICS / REPORTS  (the "data analyst" core of the project)
    # ------------------------------------------------------------------
    def get_available_months(self):
        """Union of every month that appears anywhere in the data, for the dashboard filter."""
        cur = self.conn.execute("""
            SELECT DISTINCT month FROM (
                SELECT pay_month AS month FROM employees
                UNION
                SELECT strftime('%Y-%m', exp_date) AS month FROM expenses
                UNION
                SELECT strftime('%Y-%m', rev_date) AS month FROM revenue
            )
            ORDER BY month DESC
        """)
        return [row[0] for row in cur.fetchall() if row[0]]

    def get_total_wages(self, month=None):
        query = """
            SELECT COALESCE(SUM(CASE WHEN pay_type = 'Hourly' THEN rate * hours ELSE rate END), 0)
            FROM employees
        """
        params = ()
        if month:
            query += " WHERE pay_month = ?"
            params = (month,)
        return self.conn.execute(query, params).fetchone()[0]

    def get_total_expenses(self, month=None):
        query = "SELECT COALESCE(SUM(amount), 0) FROM expenses"
        params = ()
        if month:
            query += " WHERE strftime('%Y-%m', exp_date) = ?"
            params = (month,)
        return self.conn.execute(query, params).fetchone()[0]

    def get_total_revenue(self, month=None):
        query = "SELECT COALESCE(SUM(amount), 0) FROM revenue"
        params = ()
        if month:
            query += " WHERE strftime('%Y-%m', rev_date) = ?"
            params = (month,)
        return self.conn.execute(query, params).fetchone()[0]

    def get_net_profit(self, month=None):
        revenue = self.get_total_revenue(month)
        wages = self.get_total_wages(month)
        expenses = self.get_total_expenses(month)
        return revenue - wages - expenses

    def get_expense_breakdown(self, month=None):
        """Category-level totals, used to feed the pie chart on the dashboard."""
        query = "SELECT category, SUM(amount) FROM expenses"
        params = ()
        if month:
            query += " WHERE strftime('%Y-%m', exp_date) = ?"
            params = (month,)
        query += " GROUP BY category ORDER BY SUM(amount) DESC"
        return self.conn.execute(query, params).fetchall()

    def close(self):
        self.conn.close()
