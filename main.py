import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# =====================================
# CREATE FOLDERS IF NOT EXIST
# =====================================

os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# =====================================
# LOAD DATA
# =====================================

df = pd.read_csv("data/online_retail.csv", encoding="latin1")

print("Dataset Loaded Successfully\n")
print(df.head())

# =====================================
# DATA CLEANING
# =====================================

df.dropna(subset=["CustomerID", "Description"], inplace=True)

df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

# Create Sales Column
df["Sales"] = df["Quantity"] * df["UnitPrice"]

# Date Conversion
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month

# =====================================
# KPI METRICS
# =====================================

total_sales = df["Sales"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
average_sales = df["Sales"].mean()
total_products = df["Description"].nunique()

print("\n===== KPI METRICS =====")
print("Total Sales:", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Sales:", round(average_sales, 2))
print("Total Products:", total_products)

# =====================================
# TOP PRODUCTS
# =====================================

top_products = (
    df.groupby("Description")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop Products")
print(top_products.head(10))

plt.figure(figsize=(12,6))
top_products.head(10).plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/top_products.png")
plt.close()

# =====================================
# SALES BY COUNTRY
# =====================================

country_sales = (
    df.groupby("Country")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop Countries")
print(country_sales.head(10))

plt.figure(figsize=(12,6))
country_sales.head(10).plot(kind="bar")
plt.title("Top Countries by Sales")
plt.xlabel("Country")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/country_sales.png")
plt.close()

# =====================================
# MONTHLY SALES TREND
# =====================================

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
)

plt.figure(figsize=(10,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/monthly_sales.png")
plt.close()

# =====================================
# TOP CUSTOMERS
# =====================================

top_customers = (
    df.groupby("CustomerID")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop Customers")
print(top_customers.head(10))

plt.figure(figsize=(12,6))
top_customers.head(10).plot(kind="bar")
plt.title("Top 10 Customers")
plt.xlabel("Customer ID")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/top_customers.png")
plt.close()

# =====================================
# YEARLY SALES
# =====================================

yearly_sales = (
    df.groupby("Year")["Sales"]
    .sum()
)

plt.figure(figsize=(8,5))
yearly_sales.plot(marker="o")
plt.title("Yearly Sales Performance")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/yearly_sales.png")
plt.close()

# =====================================
# DEAL ANALYSIS (TOP PRODUCTS BY QUANTITY)
# =====================================

quantity_sales = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12,6))
quantity_sales.head(10).plot(kind="bar")
plt.title("Top Products by Quantity Sold")
plt.xlabel("Product")
plt.ylabel("Quantity")
plt.tight_layout()
plt.savefig("images/top_quantity_products.png")
plt.close()

# =====================================
# CORRELATION HEATMAP
# =====================================

plt.figure(figsize=(8,6))

sns.heatmap(
    df.select_dtypes(include=["int64", "float64"]).corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("images/correlation_heatmap.png")
plt.close()

# =====================================
# SALES DISTRIBUTION
# =====================================

plt.figure(figsize=(10,5))

sns.histplot(
    df["Sales"],
    bins=50,
    kde=True
)

plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("images/sales_distribution.png")
plt.close()

# =====================================
# MONTHLY SALES HEATMAP
# =====================================

monthly_heatmap = pd.pivot_table(
    df,
    values="Sales",
    index="Year",
    columns="Month",
    aggfunc="sum"
)

plt.figure(figsize=(12,6))

sns.heatmap(
    monthly_heatmap,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu"
)

plt.title("Monthly Sales Heatmap")
plt.tight_layout()
plt.savefig("images/monthly_sales_heatmap.png")
plt.close()

# =====================================
# REPORT GENERATION
# =====================================

with open("reports/kpi_report.txt", "w") as report:
    report.write("ONLINE RETAIL SALES ANALYSIS REPORT\n")
    report.write("=" * 50 + "\n\n")

    report.write(f"Total Sales: {round(total_sales,2)}\n")
    report.write(f"Total Orders: {total_orders}\n")
    report.write(f"Total Customers: {total_customers}\n")
    report.write(f"Average Sales: {round(average_sales,2)}\n")
    report.write(f"Total Products: {total_products}\n\n")

    report.write("TOP 10 PRODUCTS\n")
    report.write(top_products.head(10).to_string())

print("\nProject Completed Successfully!")
print("Graphs saved in images folder.")
print("Report saved in reports folder.")