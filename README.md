
<div align="center">

# RETAIL SALES ANALYTICS & ETL AUTOMATION

### Data Analytics | ETL Automation | Business Intelligence

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

![Records](https://img.shields.io/badge/Records-1.5_Million-087F8C?style=flat-square)
![ETL](https://img.shields.io/badge/ETL-Automated-2563EB?style=flat-square)
![Processing](https://img.shields.io/badge/Processing-Batch-475569?style=flat-square)
![Status](https://img.shields.io/badge/Status-Completed-2E8B57?style=flat-square)

</div>

---

## 01 | PROJECT OVERVIEW

This project focuses on analyzing retail sales data and automating the ETL process using Python, MySQL, and Power BI.

The pipeline cleans and combines multiple datasets, loads the processed data into MySQL, and helps analyze business performance through an interactive Power BI dashboard.

The ETL workflow is scheduled to run daily using Windows Task Scheduler.

| **1.5 Million** | **37** | **4** | **Daily** |
|:---:|:---:|:---:|:---:|
| Records Processed | Final Columns | Source Datasets | ETL Schedule |

---

## 02 | TECHNOLOGY STACK

| Technology | Purpose |
|:---|:---|
| Python | ETL pipeline and automation |
| Pandas & NumPy | Data cleaning and transformation |
| MySQL | Data storage |
| SQLAlchemy & PyMySQL | Database connectivity |
| SQL | Business analysis |
| Power BI | Dashboard and reporting |
| Jupyter Notebook | Exploratory data analysis |
| Windows Task Scheduler | Pipeline scheduling |
| Python Logging | Execution monitoring |
| Git & GitHub | Version control |

---

## 03 | PROJECT WORKFLOW

**Raw CSV Data → Python ETL → MySQL → SQL Analysis & Power BI**

- Extract data from CSV files.
- Clean and transform data using Python.
- Load processed data into MySQL.
- Analyze business performance using SQL.
- Visualize business performance using Power BI.
- Automate ETL execution using Windows Task Scheduler.

---

## 04 | DATASET OVERVIEW

This project uses synthetic retail data to demonstrate large-scale data processing, ETL automation, and business analytics.

| Dataset | Records |
|:---|---:|
| Customers | 50,000 |
| Products | 5,000 |
| Orders | 1,000,000 |
| Order Items | 1,500,000 |
| **Final Sales Dataset** | **1,500,000** |

**Final Dataset Size:** 1,500,000 rows × 37 columns

The datasets include customer details, product information, order transactions, payment methods, discounts, sales, costs, and profit.

---

## 05 | ETL PIPELINE & AUTOMATION

### Extract

- Loaded four source CSV datasets using Pandas.
- Checked dataset structure and data types.

### Transform

- Checked missing values and duplicate records.
- Converted date columns into datetime format.
- Combined customer, product, order, and order item datasets.
- Removed redundant columns.
- Created year, month, month name, quarter, and year-month columns.
- Exported the final processed dataset.

### Load

- Connected Python to MySQL using SQLAlchemy and PyMySQL.
- Loaded records in batches of 50,000.
- Used a staging table to replace the existing sales table after validation.
- Verified the final record count.

### Data Validation

| Validation | Result |
|:---|---:|
| Source Missing Values | 0 |
| Source Duplicate Records | 0 |
| Final CSV Records | 1,500,000 |
| MySQL Records | 1,500,000 |
| Record Count Validation | Passed |

### Automation

![Schedule](https://img.shields.io/badge/Schedule-Daily_9_PM-2563EB?style=flat-square)
![Logging](https://img.shields.io/badge/Logging-Enabled-087F8C?style=flat-square)
![Test](https://img.shields.io/badge/Test-Successful-2E8B57?style=flat-square)

- Automated the ETL and MySQL loading scripts.
- Scheduled daily execution at 9:00 PM.
- Recorded execution time, errors, and pipeline status.
- Stored database credentials in a local environment file.
- Successfully tested the scheduled ETL workflow.

**Tested Execution Time:** Approximately 5.23 minutes.
 ### Automation Execution Proof

![ETL Automation Proof](./ETL_Automation_Proof.png)

The scheduled ETL task was tested successfully using Windows Task Scheduler, with an exit code of 0 and no missed runs at the time of testing.

Scheduled execution depends on the configured Windows login and power settings.

---

## 06 | SQL BUSINESS ANALYSIS

Used SQL queries to analyze:

- Total sales, profit, orders, and customers.
- Monthly and yearly sales trends.
- Product and category performance.
- Customer segment performance.
- Payment methods and order status.
- Monthly running sales totals.
- Month-over-month sales growth.

**SQL File:** [retail_sales_analysis.sql](retail_sales_analysis.sql)

---

## 07 | POWER BI DASHBOARD

### Business Performance Overview

| TOTAL SALES | TOTAL PROFIT | TOTAL ORDERS |
|:---:|:---:|:---:|
| **17.34 B** | **2.46 B** | **1 M** |

| TOTAL CUSTOMERS | PROFIT MARGIN | QUANTITY SOLD |
|:---:|:---:|:---:|
| **50 K** | **14.18%** | **4.49 M** |

### Dashboard Preview

![Retail Sales Dashboard](./Retail_sales_dashboard.png)

### Dashboard Features

- Monthly sales trend
- Sales distribution by category
- Top 5 states by sales
- Sales by customer segment
- Profit margin by customer segment
- Profit by category
- Top 5 products by sales

### Interactive Filters

- Month
- State
- Category
- Year

### Key Business Findings

- Consumer customers contributed the highest sales.
- Electronics was the highest revenue-generating category.
- UPI was the leading payment method by sales value.
- The overall profit margin was approximately 14.18%.

The monthly sales chart shows combined sales by calendar month across the selected years.

The dashboard is connected to MySQL and can be manually refreshed after the ETL pipeline updates the database.

---

## 08 | PROJECT STRUCTURE

```text
Retail_Sales_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── pipeline.log
│
├── notebooks/
│   └── retail_sales_analysis.ipynb
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── load_to_mysql.py
│   └── run_pipeline.py
│
├── .env
├── .gitignore
├── README.md
├── retail_sales_analysis.sql
├── retail_sales.pbix
└── Retail_sales_dashboard.png
```

This is the local project structure. Database credentials, large datasets, and execution logs are kept locally and should not be included in the public repository.

---

## 09 | HOW TO RUN THE PROJECT

### Prerequisites

- Python
- MySQL Server
- Power BI Desktop
- Source CSV datasets

### Install Dependencies

```bash
pip install pandas numpy sqlalchemy pymysql python-dotenv
```

### Configure the Project

1. Place the source CSV files inside `data/raw/`.
2. Create a local `.env` file with MySQL connection settings.
3. Ensure the `retail_sales_db` database and initial `sales_data` table are available.

### Run the ETL Pipeline

```bash
python scripts/run_pipeline.py
```

### Verify the Output

- Check the pipeline execution logs.
- Verify the record count in MySQL.
- Execute the SQL analysis queries.
- Open and refresh the Power BI dashboard.

---

<div align="center">

### SKILLS DEMONSTRATED

![ETL](https://img.shields.io/badge/ETL_Development-1E40AF?style=flat-square)
![Automation](https://img.shields.io/badge/Data_Automation-087F8C?style=flat-square)
![SQL](https://img.shields.io/badge/SQL_Analytics-1E40AF?style=flat-square)
![Validation](https://img.shields.io/badge/Data_Validation-087F8C?style=flat-square)
![BI](https://img.shields.io/badge/Business_Intelligence-1E40AF?style=flat-square)

---

### AUTHOR

**Yukta Jambhale**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Yuktajambhale)
[![Portfolio](https://img.shields.io/badge/Portfolio-1E40AF?style=for-the-badge&logo=googlechrome&logoColor=white)](https://yuktajambhale.github.io)

</div>
