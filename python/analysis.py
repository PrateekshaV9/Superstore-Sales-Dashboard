import pandas as pd

# Load data
df = pd.read_csv(r'C:\Users\Admin\Desktop\superstore-dashboard\superstore.csv', encoding='latin-1')

# Basic clean
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Quarter'] = df['Order Date'].dt.quarter
df['Year'] = df['Order Date'].dt.year

# Key insight 1 — Q4 is peak season
quarterly_sales = df.groupby(['Year', 'Quarter'])['Sales'].sum().reset_index()
print("Sales by Quarter:\n", quarterly_sales)

# Key insight 2 — Technology is top revenue category
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print("\nSales by Category:\n", category_sales)

# Key insight 3 — Regional breakdown
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print("\nSales by Region:\n", region_sales)

# Export clean version for Power BI
df.to_csv(r'C:\Users\Admin\Desktop\superstore-dashboard\python\superstore_clean.csv', index=False)
print("\nClean file exported!")