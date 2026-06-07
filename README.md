# Vendor Performance Data Analysis

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

Vendor relationships, inventory efficiency, and profitability are critical drivers of business success in the retail and wholesale industry. This project analyzes over **15 million records** across purchases, sales, inventory, pricing, and vendor invoices to identify performance bottlenecks, profitability opportunities, inventory risks, and vendor dependencies.

The project combines **Python, SQL, SQLite, and Power BI** to build an end-to-end analytics pipeline and interactive dashboard for business decision-making.

---

## Business Problem

Organizations often face challenges such as:

- Vendor dependency risks
- Slow-moving inventory
- Inefficient pricing strategies
- Hidden profitability gaps
- Excess inventory holding costs

This analysis aims to:

- Identify underperforming brands requiring promotional or pricing adjustments
- Determine vendors contributing most to sales and purchases
- Analyze the impact of bulk purchasing on unit costs
- Assess inventory turnover efficiency
- Compare profitability across vendor segments
- Quantify inventory and procurement risks

---

## Dataset Information

| Dataset | Records |
|----------|---------:|
| Sales | 12,825,363 |
| Purchases | 2,372,474 |
| End Inventory | 224,489 |
| Begin Inventory | 206,529 |
| Purchase Prices | 12,261 |
| Vendor Sales Summary | 10,692 |
| Vendor Invoice | 5,543 |

### Data Sources

- sales.csv
- purchases.csv
- purchase_prices.csv
- vendor_invoice.csv
- begin_inventory.csv
- end_inventory.csv

Due to GitHub file size limitations, the raw datasets are not included in this repository.

The final processed dataset (`vendor_sales_summary.csv`) is provided for analysis and dashboard reproduction.
---

## Tech Stack

- Python
- Pandas
- NumPy
- SQLite
- SQLAlchemy
- Matplotlib
- Seaborn
- Power BI
- Logging

---

## Project Architecture

```text
Raw CSV Files
      │
      ▼
Data Ingestion Pipeline
(ingestion_db.py)
      │
      ▼
SQLite Database
(inventory.db)
      │
      ▼
Vendor Summary Creation
(get_vendor_summary.py)
      │
      ▼
Feature Engineering
 ├── Gross Profit
 ├── Profit Margin
 ├── Stock Turnover
 ├── Sales-to-Purchase Ratio
 └── Freight Cost
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Business Insights
      │
      ▼
Power BI Dashboard
```

---

## Project Structure

```text
vendor-performance-data-analysis/
│
├── data/
│   ├── begin_inventory.csv
│   ├── end_inventory.csv
│   ├── purchase_prices.csv
│   ├── purchases.csv
│   ├── sales.csv
│   ├── vendor_invoice.csv
│   └── vendor_sales_summary.csv
│
├── logs/
│   ├── ingestion_db.log
│   └── get_vendor_summary.log
│
├── ingestion_db.py
├── get_vendor_summary.py
├── logger_config.py
├── inventory.db
│
├── ed_analysis.ipynb
├── vendor_performance_analysis.ipynb
│
├── REPORT.pdf
├── .gitignore
└── README.md
```

---

## Data Engineering Pipeline

### 1. Data Ingestion

Raw CSV files are loaded into SQLite tables using SQLAlchemy.

Features:

- Automated CSV discovery
- SQLite ingestion
- Execution logging
- Table replacement support

### 2. Data Integration

Data from:

- Purchases
- Sales
- Vendor Invoices
- Purchase Prices

are merged using SQL joins to create a consolidated analytical dataset.

### 3. Data Cleaning

Performed:

- Missing value handling
- Datatype conversion
- Text standardization
- Duplicate checks

### 4. Feature Engineering

Created business KPIs:

| Feature | Description |
|----------|------------|
| GrossProfit | Sales − Purchase Cost |
| ProfitMargin | Profitability Percentage |
| StockTurnover | Sales Quantity / Purchase Quantity |
| SalesToPurchaseRatio | Sales Efficiency Metric |
| FreightCost | Total Freight Expense |

---

## Dashboard KPIs

| KPI | Value |
|------|--------:|
| Total Sales | $441.41M |
| Total Purchases | $307.34M |
| Gross Profit | $134.07M |
| Profit Margin | 38.72% |
| Unsold Inventory Capital | $2.71M |

---

## Key Business Questions & Findings

### 1. Which brands require promotional or pricing adjustments?

Brands with:

- Low sales
- High profit margins

were identified as candidates for targeted promotions and marketing campaigns.

**Finding:** 198 brands were identified in this category.

---

### 2. Are purchases concentrated among a small number of vendors?

**Finding:**

Top 10 vendors contribute:

- 65.69% of total purchases

Remaining vendors contribute:

- 34.31%

This indicates potential vendor dependency and supply chain risk.

---

### 3. Does bulk purchasing reduce costs?

**Finding:**

| Order Size | Unit Cost |
|------------|----------:|
| Small | $39.07 |
| Medium | $15.49 |
| Large | $10.78 |

Bulk purchases achieve approximately **72% lower unit costs**.

---

### 4. Which vendors have low inventory turnover?

**Finding:**

Unsold Inventory Capital:

**$2.71 Million**

Low-turnover vendors were identified for inventory optimization initiatives.

---

### 5. Do top vendors generate higher profit margins?

**Finding:**

| Vendor Group | Average Margin |
|--------------|--------------:|
| Top Vendors | 31.17% |
| Low-Performing Vendors | 41.55% |

Interestingly, low-performing vendors maintain significantly higher margins despite lower sales volumes.

---

### 6. Is the profitability difference statistically significant?

**H₀:** No significant difference exists between vendor groups.

**H₁:** A significant difference exists.

**Result:** Null hypothesis rejected.

The two vendor groups operate under distinct profitability models.

---

## Exploratory Data Analysis Highlights

### Negative Profit Detection

Detected transactions with:

- Negative gross profits
- Zero sales
- Extremely low margins

These records were filtered before analysis.

### Correlation Insights

| Relationship | Correlation |
|-------------|------------:|
| Purchase Qty vs Sales Qty | 0.999 |
| Purchase Price vs Gross Profit | -0.016 |
| Profit Margin vs Sales Price | -0.179 |
| Stock Turnover vs Profit Margin | -0.055 |

---

## Dashboard Features

### Executive Summary

- Sales KPIs
- Profit KPIs
- Inventory KPIs

### Vendor Analysis

- Purchase contribution
- Top vendors by sales
- Vendor dependency analysis

### Brand Analysis

- Top brands
- High-margin brands
- Low-performing brands

### Inventory Analysis

- Stock turnover
- Unsold capital tracking

---

## Business Impact

This analysis enables organizations to:

- Reduce inventory holding costs
- Improve procurement decisions
- Mitigate vendor concentration risk
- Increase profitability through pricing optimization
- Identify hidden growth opportunities

---

## Future Improvements

- Predict vendor profitability using Machine Learning
- Demand forecasting for inventory optimization
- Automated anomaly detection
- Real-time dashboard integration
- Supplier risk scoring system

---

## Installation

```bash
git clone https://github.com/snp-007/vendor-performance-analysis.git

cd vendor-performance-data-analysis

pip install -r requirements.txt
```

## Run the Project

### Ingest Data

```bash
python ingestion_db.py
```

### Create Vendor Summary

```bash
python get_vendor_summary.py
```

### Perform Analysis

```bash
jupyter notebook
```

Open:

```text
vendor_performance_analysis.ipynb
```

---

## Results

✔ Processed over **15 million records**

✔ Built automated SQLite ingestion pipeline

✔ Generated vendor-level profitability metrics

✔ Developed Power BI executive dashboard

✔ Identified vendor dependency and inventory optimization opportunities

---

## Author

**Siba Narayana Parida**
 
National Institute of Technology Rourkela

Interests:

- Data Analytics
- Data Science
- Machine Learning
- Business Intelligence

---

## License

This project is licensed under the MIT License.