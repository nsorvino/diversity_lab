import pandas as pd

# Load
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

# Standardize data
customers.columns = customers.columns.str.strip()
orders.columns = orders.columns.str.strip()
customers['customer_id'] = customers['customer_id'].str.upper().str.strip()
orders['customer_id'] = orders['customer_id'].str.upper().str.strip()
customers['region'] = customers['region'].astype(str).str.strip().str.title()

# Join
orders_customers = orders.merge(customers[['customer_id', 'region']], on='customer_id', how='left')

# Quick sanity preview
print("=== Sanity-check customers/orders merge ===")
print(orders_customers.head(), "\n")

# Summary by region
summary_by_region = (
    orders_customers
    .groupby('region', observed=True)
    .agg(total_orders=('order_id', 'count'), total_revenue=('amount', 'sum'))
    .reset_index()
    .sort_values('region')
)
print("=== Total orders and revenue by region ===")
print(summary_by_region, "\n")

# Average total revenue per customer
revenue_per_customer = orders_customers.groupby('customer_id', observed=True).agg(total_revenue=('amount', 'sum'))
average_per_customer = revenue_per_customer['total_revenue'].mean()
print(f"=== Average order amount per customer: {average_per_customer:.2f} ===\n")

# Top 3 product categories by revenue
top3_categories = (
    orders_customers
    .groupby('product_category', observed=True)
    .agg(total_revenue=('amount', 'sum'))
    .reset_index()
    .sort_values('total_revenue', ascending=False)
    .head(3)
)
print("=== Top 3 product categories by revenue ===")
print(top3_categories, "\n")

# robust date parsing and monthly revenue
orders_customers['order_date'] = orders_customers['order_date'].astype(str).str.strip()

# try strict format first, then fallback to flexible parsing for failures
parsed = pd.to_datetime(orders_customers['order_date'], format='%m/%d/%y', errors='coerce')
if parsed.isna().any():
    parsed.loc[parsed.isna()] = pd.to_datetime(orders_customers.loc[parsed.isna(), 'order_date'], errors='coerce', dayfirst=False)

# drop rows that still failed to parse (and warn)
if parsed.isna().any():
    print("WARNING: some order_date values could not be parsed:")
    print(orders_customers.loc[parsed.isna(), ['order_id', 'order_date']], "\n")
orders_customers = orders_customers.assign(order_date=parsed).dropna(subset=['order_date']).copy()

# Total revenue per month
orders_customers['year_month'] = orders_customers['order_date'].dt.to_period('M')
revenue_per_month = orders_customers.groupby('year_month', observed=True).agg(total_revenue=('amount', 'sum')).reset_index()
print("=== Total revenue per month ===")
print(revenue_per_month, "\n")

# Detect unusually high/low months (2 standard deviations)
mean_rev = revenue_per_month['total_revenue'].mean()
std_rev = revenue_per_month['total_revenue'].std()
high_threshold, low_threshold = mean_rev + 2*std_rev, mean_rev - 2*std_rev

unusual_months = revenue_per_month[(revenue_per_month['total_revenue'] > high_threshold) |
                                   (revenue_per_month['total_revenue'] < low_threshold)]

print("=== Unusually high or low revenue months ===")
print("No unusually high or low revenue months found." if unusual_months.empty else unusual_months)
print()

import matplotlib.pyplot as plt

# 1. Revenue % Share by Region (Pie Chart)
plt.figure()
plt.pie(
    summary_by_region['total_revenue'],
    labels=summary_by_region['region'],
    autopct='%1.1f%%'
)
plt.title("Revenue Share by Region")
plt.show()

# 2. Product Category Revenue
plt.figure()
plt.bar(top3_categories['product_category'], top3_categories['total_revenue'])
plt.title("Top 3 Product Categories by Revenue")
plt.ylabel("Total Revenue ($)")
plt.xlabel("Category")
plt.show()

