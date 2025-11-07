# Customers & Orders Analysis

This repository contains a small data analysis that joins customers and orders, computes regional and product summaries, and produces two visuals:
- Revenue share by region (pie chart)
- Top 3 product categories by revenue (bar chart)

Files:
- `customers.csv` — customer metadata (must be present)
- `orders.csv` — order records (must be present)
- `customers_orders_analysis.py` — the analysis script
- `requirements.txt` — Python package requirements

---

## Requirements

- Python 3.8+ (3.10 or 3.11 recommended)
- `pandas` and `matplotlib` (see `requirements.txt`)

---

## Setup & Run (recommended)

> **Important:** Make sure `customers.csv` and `orders.csv` are present in the same directory as the script before running.

### Windows (PowerShell)

1. Create a virtual environment and activate it:
```powershell
python -m venv .venv
.venv\Scripts\Activate
```

2. Upgrade `pip` and install requirements:
```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the script:
```
python customers_orders_analysis.py
```

### macOS / Linus (bash / zsh)

1. Create a virtual environment and activate it:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Upgrade `pip` and install requirements:
```
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the script:
```
python3 customers_orders_analysis.py
```

---

## What the script does

1. Loads `customers.csv` and `orders.csv`.

2. Standardizes keys and category/region text (trimming and consistent casing).

3. Joins orders with customer regions.

4. Prints summary tables:
- Total orders & revenue by region
- Average revenue per customer
- Top product categories by revenue
- Total revenue per month and any unusually high/low months (±2 standard deviations)

5. Produces two visualizations using `matplotlib`:
- `Figure_1.png` — Revenue share by region (pie chart)
- `Figure_2.png` — Top 3 product categories by revenue (bar chart)

By default, the provided script saves `Figure_1.png` and `Figure_2.png` into the working directory (or displays them if run interactively depending on environment). `SUMMARY.md` contains a short written summary of the findings.

---

## Deliverables included

- `customers_orders_analysis.py` — the analysis script

- `customers.csv`, orders.csv — example data (you should supply your own)

- `Figure_1.png` — Revenue Share by Region (pie)

- `Figure_2.png` — Top 3 Product Categories by Revenue (bar)

- `SUMMARY.md` — written summary of findings & recommendations

---

🚀 ヽ(•‿•)ノ 🌟

