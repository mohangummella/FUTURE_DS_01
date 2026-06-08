# 🛒 Online Retail Sales Analysis

## 📖 Project Overview

The **Online Retail Sales Analysis** project focuses on exploring and analyzing retail transaction data to uncover meaningful business insights. Using Python and data analytics libraries, the project performs data cleaning, calculates key performance indicators (KPIs), and generates visualizations that help understand customer behavior, product performance, and sales trends.

This project demonstrates practical skills in **Data Analysis**, **Business Intelligence**, **Data Visualization**, and **Retail Analytics**.

---

## 🎯 Objectives

The main goals of this project are:

* Clean and preprocess retail transaction data
* Calculate important business KPIs
* Identify top-performing products
* Analyze customer purchasing patterns
* Examine country-wise sales performance
* Track monthly and yearly sales trends
* Generate reports and visual insights for decision-making

---

## 📂 Dataset

The project uses the **Online Retail Dataset**, which contains transaction records from an online retail business.

### Dataset Features

| Column      | Description                |
| ----------- | -------------------------- |
| InvoiceNo   | Unique invoice number      |
| StockCode   | Product identifier         |
| Description | Product description        |
| Quantity    | Quantity purchased         |
| InvoiceDate | Transaction date and time  |
| UnitPrice   | Price per unit             |
| CustomerID  | Unique customer identifier |
| Country     | Customer country           |

---

## 🧹 Data Cleaning & Preprocessing

To ensure accurate analysis, the following preprocessing steps were performed:

* Removed rows with missing Customer IDs
* Removed rows with missing product descriptions
* Filtered out negative quantities
* Removed records with zero or negative prices
* Converted InvoiceDate into datetime format
* Created additional columns:

  * Sales = Quantity × UnitPrice
  * Month
  * Year

---

## 📊 Key Performance Indicators (KPIs)

The project calculates several important metrics:

* 💰 Total Sales Revenue
* 🧾 Total Orders
* 👥 Total Customers
* 📦 Total Products
* 📈 Average Sales Value

These KPIs provide a quick snapshot of overall business performance.

---

## 📈 Analysis Performed

### 1. Top Products by Sales

Identifies products generating the highest revenue.

### 2. Country-Wise Sales Analysis

Shows which countries contribute the most sales.

### 3. Monthly Sales Trend

Tracks revenue patterns across months.

### 4. Top Customers Analysis

Finds customers with the highest spending.

### 5. Yearly Sales Performance

Evaluates sales growth over different years.

### 6. Product Demand Analysis

Highlights products sold in the highest quantities.

### 7. Correlation Analysis

Examines relationships between numerical variables.

### 8. Sales Distribution Analysis

Analyzes the distribution of transaction sales values.

### 9. Monthly Sales Heatmap

Visualizes seasonal sales patterns and peak business periods.

---

## 📷 Visualizations Generated

The project automatically creates the following visualizations:

### Sales Analysis

* Top 10 Products by Sales
* Top 10 Countries by Sales
* Monthly Sales Trend
* Yearly Sales Performance

### Customer Analysis

* Top 10 Customers

### Product Analysis

* Top Products by Quantity Sold

### Advanced Analytics

* Correlation Heatmap
* Sales Distribution Histogram
* Monthly Sales Heatmap

All charts are saved in the **images/** folder.

---

## 📁 Project Structure

```text
OnlineRetailProject/
│
├── data/
│   └── online_retail.csv
│
├── images/
│   ├── top_products.png
│   ├── country_sales.png
│   ├── monthly_sales.png
│   ├── top_customers.png
│   ├── yearly_sales.png
│   ├── top_quantity_products.png
│   ├── correlation_heatmap.png
│   ├── sales_distribution.png
│   └── monthly_sales_heatmap.png
│
├── reports/
│   └── kpi_report.txt
│
├── online_retail_analysis.py
│
└── README.md
```

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## ⚙️ Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

---

## ▶️ Running the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/mohangummella/online-retail-sales-analysis.git
```

### Step 2: Navigate to Project Folder

```bash
cd online-retail-sales-analysis
```

### Step 3: Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 4: Run the Analysis

```bash
python online_retail_analysis.py
```

---

## 📄 Output

After execution:

### Generated Visualizations

Saved inside:

```text
images/
```

### KPI Report

Saved inside:

```text
reports/kpi_report.txt
```

### Console Output

Displays:

* Total Sales
* Total Orders
* Total Customers
* Average Sales
* Total Products
* Top Products
* Top Countries
* Top Customers

---

## 💡 Business Insights

This project helps answer important business questions such as:

* Which products generate the most revenue?
* Which countries contribute the highest sales?
* Who are the most valuable customers?
* What are the monthly sales trends?
* Which products are most frequently purchased?
* How does sales performance change over time?

The insights can support inventory management, marketing strategies, and customer retention efforts.

---

## 🚀 Future Enhancements

Potential improvements include:

* Customer Segmentation (RFM Analysis)
* Sales Forecasting using Machine Learning
* Customer Lifetime Value Analysis
* Market Basket Analysis
* Interactive Dashboard with Power BI
* Tableau Dashboard Integration
* Real-Time Retail Analytics

---

## 🎓 Skills Demonstrated

This project showcases:

* Data Cleaning
* Data Wrangling
* Exploratory Data Analysis (EDA)
* Business Analytics
* Data Visualization
* Reporting & KPI Generation
* Python Programming
* Retail Sales Analytics

---

## 👨‍💻 Author

**Mohan Gummella**

GitHub: https://github.com/mohangummella

Passionate about Data Analytics, Business Intelligence, and Python-based Data Science projects.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub and sharing it with others interested in Data Analytics and Retail Sales Analysis.
