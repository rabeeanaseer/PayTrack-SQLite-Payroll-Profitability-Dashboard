<div align="center">

# 💰 PayTrack — SQLite Payroll & Profitability Dashboard

**A lightweight desktop app that turns raw payroll, expense, and revenue data into live business KPIs — no server, no browser, just SQL and a clean GUI.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-2CC985?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Matplotlib](https://img.shields.io/badge/Charts-Matplotlib-11557C?style=flat-square&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square)](#)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)](#)

</div>

---

## 📖 Overview

**PayTrack** is a desktop payroll and profitability tool built for a data analytics
portfolio project. It models a small business's core financial data — employee wages,
company expenses, and revenue — in a local **SQLite** database, then uses hand-written
**SQL aggregations** (`SUM`, `GROUP BY`, `strftime`) to calculate monthly KPIs like total
wages, total expenses, total revenue, and net profit.

The interface is built entirely with **CustomTkinter** (no web framework, no browser) and
includes a live dashboard with **Matplotlib** charts, month-by-month filtering, and one-click
CSV export of every table and report.

> Built to demonstrate the full analyst workflow in miniature: schema design → SQL logic → visualization, wrapped in a real, usable desktop tool.

---

## 🎥 Demo

> _Add your walkthrough video or GIF here — e.g. drag and drop into this section on GitHub, or embed a link:_

```
[Watch the demo](your-video-link-here)
```

<!-- Example once you have a recording:
https://github.com/user-attachments/assets/your-video-id
-->

---

## ✨ Features

- 👥 **Employee management** — add hourly or salaried staff, auto-computed gross pay per month
- 🧾 **Expense tracking** — categorized company expenses with date logging
- 💵 **Revenue logging** — track income by source and date
- 📊 **Live dashboard** — KPI cards for Total Revenue, Wages, Expenses, and Net Profit
- 📅 **Month filter** — instantly recalculate every KPI and chart for any month, or "All Time"
- 📈 **Visual reports** — bar chart (revenue vs. wages vs. expenses) + pie chart (expense breakdown by category)
- 📤 **CSV export** — export any table, or a full KPI summary report, with one click
- 🗄️ **Zero setup database** — SQLite file is created automatically on first run

---

## 🛠️ Tech Stack

| Layer         | Technology                          |
|---------------|--------------------------------------|
| Database      | SQLite3 (raw SQL, no ORM)            |
| GUI           | CustomTkinter                        |
| Charts        | Matplotlib (embedded in Tkinter)     |
| Language      | Python 3.9+                          |

---

## 📸 Screenshots

> _Add screenshots of the Employees, Expenses, and Dashboard tabs here._

| Employees Tab | Dashboard Tab |
|---|---|
| _screenshot here_ | _screenshot here_ |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher

### Installation

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
```

### (Optional) Load sample data

```bash
python seed_data.py
```

### Run the app

```bash
python app.py
```

The `payroll.db` SQLite file is created automatically in the project folder on first run.

---

## 🗂️ Project Structure

```
payroll_project/
├── database.py      # SQLite schema + all SQL queries (data layer)
├── app.py            # CustomTkinter GUI — Employees / Expenses / Revenue / Dashboard
├── export.py          # CSV export logic
├── seed_data.py      # Optional demo data loader
├── requirements.txt
└── payroll.db         # Auto-generated on first run
```

---

## 🧮 Core Calculation

```
Net Profit = Total Revenue − Total Wages − Total Expenses
```

Where:
- **Hourly wages** = `rate × hours`
- **Salaried wages** = flat `rate` for the period

All computed directly in SQL via `SUM()` and `CASE WHEN`, filterable by month.

---

## 🗺️ Roadmap

- [ ] PDF export for reports
- [ ] Tax / insurance deductions table for accurate net pay
- [ ] Month-over-month trend line charts
- [ ] Employee attendance tracking feeding into hourly pay

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the
[issues page](../../issues) or open a pull request.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

Made with 🐍 Python, 🗄️ SQLite, and a bit of ☕

</div>
