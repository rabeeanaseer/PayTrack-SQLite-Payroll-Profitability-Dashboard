"""
export.py
---------
CSV export helpers. Kept separate from database.py (which owns SQL)
and app.py (which owns the GUI) so each file has one job.

Every function takes data that's already been fetched from PayrollDB
and writes it out to a CSV file at the given path.
"""

import csv


def export_employees_csv(rows, filepath):
    """rows: output of PayrollDB.get_employees()"""
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Position", "Pay Type", "Rate", "Hours", "Pay Month", "Gross Pay"])
        for emp_id, name, position, pay_type, rate, hours, month, gross in rows:
            writer.writerow([emp_id, name, position, pay_type, f"{rate:.2f}",
                              hours if pay_type == "Hourly" else "", month, f"{gross:.2f}"])


def export_expenses_csv(rows, filepath):
    """rows: output of PayrollDB.get_expenses()"""
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Category", "Description", "Amount", "Date"])
        for exp_id, category, description, amount, exp_date in rows:
            writer.writerow([exp_id, category, description, f"{amount:.2f}", exp_date])


def export_revenue_csv(rows, filepath):
    """rows: output of PayrollDB.get_revenue()"""
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Source", "Amount", "Date"])
        for rev_id, source, amount, rev_date in rows:
            writer.writerow([rev_id, source, f"{amount:.2f}", rev_date])


def export_summary_csv(month_label, revenue, wages, expenses, profit, breakdown, filepath):
    """
    Writes a one-page KPI report: headline totals plus the expense
    breakdown by category, for whichever month (or "All Time") is
    currently selected on the dashboard.
    """
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Payroll Summary Report"])
        writer.writerow(["Period", month_label])
        writer.writerow([])
        writer.writerow(["Metric", "Amount"])
        writer.writerow(["Total Revenue", f"{revenue:.2f}"])
        writer.writerow(["Total Wages", f"{wages:.2f}"])
        writer.writerow(["Total Expenses", f"{expenses:.2f}"])
        writer.writerow(["Net Profit", f"{profit:.2f}"])
        writer.writerow([])
        writer.writerow(["Expense Breakdown by Category"])
        writer.writerow(["Category", "Amount"])
        for category, amount in breakdown:
            writer.writerow([category, f"{amount:.2f}"])
