
<div align="center">

# RETAIL SALES ANALYTICS & ETL AUTOMATION

### Data Analytics | Data Automation | Business Intelligence | Web Application

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

![Records](https://img.shields.io/badge/Records-1.5_Million-087F8C?style=flat-square)
![ETL](https://img.shields.io/badge/ETL-Automated-2563EB?style=flat-square)
![Processing](https://img.shields.io/badge/Processing-Batch-475569?style=flat-square)
![Status](https://img.shields.io/badge/Status-Completed-2E8B57?style=flat-square)

</div>

---

## PROJECT DEMO VIDEO

<div align="center">

[![Watch Project Demo](https://img.shields.io/badge/Watch-Project_Demo-2563EB?style=for-the-badge&logo=youtube&logoColor=white)](./demo/retail_sales_demo.mp4)

**Complete Project Demonstration**

**Duration:** 3 Minutes 35 Seconds

</div>

The demo provides a practical walkthrough of the Retail Sales Analytics and ETL Automation system.

### Demo Highlights

- Retail Data Portal
- CSV File Upload
- Automated ETL Processing
- Data Processing Results
- Manual Order Entry Interface
- Execution History
- Power BI Dashboard Refresh
- Updated Business Performance Metrics

[View or Download Demo Video](./demo/retail_sales_demo.mp4)

---

## 01 | PROJECT OVERVIEW

An end-to-end retail sales analytics and data automation project developed using Python, MySQL, Flask, and Power BI.

The system processes large retail datasets, automates data preparation and database loading, provides a web interface for managing new retail transactions, and generates interactive business intelligence reports.

| **1.5 Million+** | **37** | **4** | **Daily** |
|:---:|:---:|:---:|:---:|
| Sales Records | Final Columns | Source Datasets | ETL Schedule |

### Project Objectives

- Automate repetitive data processing tasks.
- Process and validate large retail datasets.
- Store processed data in MySQL.
- Enable CSV uploads and manual order entry.
- Monitor pipeline execution and errors.
- Generate meaningful business insights using SQL and Power BI.
- Reduce manual intervention in data processing.

---

## 02 | TECHNOLOGY STACK

| Technology | Purpose |
|:---|:---|
| Python | ETL development and automation |
| Pandas & NumPy | Data cleaning and transformation |
| MySQL | Database storage |
| SQLAlchemy & PyMySQL | Database connectivity |
| SQL | Business analysis |
| Power BI | Dashboard and reporting |
| Flask | Web application and backend APIs |
| HTML, CSS & JavaScript | Website development |
| FileLock | Pipeline execution control |
| Jupyter Notebook | Exploratory data analysis |
| Matplotlib & Seaborn | Data visualization |
| Windows Task Scheduler | Scheduled automation |
| Python Logging | Execution monitoring |
| Git & GitHub | Version control |

---

## 03 | PROJECT ARCHITECTURE

```mermaid
flowchart TD
    A["RETAIL DATA PORTAL<br/>CSV Upload and Manual Order"]
    B["DATA VALIDATION"]
    C["RAW CSV DATASETS"]
    D["PYTHON ETL AUTOMATION"]
    E["MYSQL DATABASE"]
    F["SQL ANALYSIS AND POWER BI"]

    A --> B --> C --> D --> E --> F

    style A fill:#1E40AF,color:#fff,stroke:#1E40AF
    style B fill:#087F8C,color:#fff,stroke:#087F8C
    style C fill:#475569,color:#fff,stroke:#475569
    style D fill:#1E40AF,color:#fff,stroke:#1E40AF
    style E fill:#087F8C,color:#fff,stroke:#087F8C
    style F fill:#1E40AF,color:#fff,stroke:#1E40AF
```

### Automation & Monitoring

| Component | Function |
|:---|:---|
| Windows Task Scheduler | Daily ETL execution |
| Pipeline Logs | Execution status and error monitoring |
| Execution History | CSV upload and manual order history |
| Power BI Refresh | Retrieve updated data from MySQL |

The system supports scheduled batch processing and user-triggered ETL execution.

Scheduled execution starts directly from the existing raw CSV datasets.

---

## 04 | DATASET OVERVIEW

The project uses synthetic retail data to demonstrate large-scale data processing, automation, and business analytics.

### Dataset Size

| Dataset | Initial Records | Verified Test Records |
|:---|---:|---:|
| Customers | 50,000 | 50,010 |
| Products | 5,000 | 5,010 |
| Orders | 1,000,000 | 1,000,011 |
| Order Items | 1,500,000 | 1,500,011 |
| **Final Sales Dataset** | **1,500,000** | **1,500,011** |

**Final Dataset Columns:** 37

An additional set of 10 records per source dataset was generated for the project demonstration, with an expected final sales record count of 1,500,021.

The verified test results and dashboard screenshots below represent earlier completed executions.

### Dataset Information

- Customer details
- Product information and categories
- Order transactions
- Payment methods
- Shipping information
- Product quantities
- Sales and discounts
- Costs and profit

---

## 05 | ETL PIPELINE

### Extract

- Loaded four source CSV datasets using Pandas.
- Inspected dataset structure and data types.
- Checked missing values and duplicate records.

### Transform

- Converted date columns into datetime format.
- Combined customer, product, order, and order item datasets.
- Removed redundant columns.
- Created year, month, month name, quarter, and year-month columns.
- Validated the final dataset.
- Exported the processed sales dataset.

### Load

- Connected Python to MySQL using SQLAlchemy and PyMySQL.
- Loaded data in batches of 50,000 records.
- Used a staging table before replacing the existing sales table.
- Verified the final record count.

### Data Validation

| Validation | Result |
|:---|:---:|
| Initial Source Missing Values | 0 |
| Initial Source Duplicate Records | 0 |
| Verified Processed Records | 1,500,011 |
| Verified MySQL Records | 1,500,011 |
| Record Count Validation | Passed |

---

## 06 | ETL AUTOMATION & MONITORING

![Schedule](https://img.shields.io/badge/Schedule-Daily_9_PM-2563EB?style=flat-square)
![Logging](https://img.shields.io/badge/Logging-Enabled-087F8C?style=flat-square)
![Validation](https://img.shields.io/badge/Validation-Enabled-2E8B57?style=flat-square)

### Automation Features

- Automated execution of ETL and MySQL loading scripts.
- Configured daily execution at 9:00 PM using Windows Task Scheduler.
- Recorded execution time, pipeline status, and errors.
- Stored database credentials in a local environment file.
- Used file locking to prevent overlapping pipeline executions.
- Maintained data backups during web-triggered processing.

### Automation Execution Proof

<div align="center">

<img src="./ETL_Automation_Proof.png" alt="ETL Automation Proof" width="95%">

</div>

The scheduled ETL task was successfully tested using Windows Task Scheduler.

Scheduled execution depends on Windows login settings, power settings, and MySQL service availability.

---

## 07 | RETAIL DATA PORTAL

A Flask-based local web application that allows users to manage retail data without manually executing Python scripts.

The portal provides three main features:

- CSV Upload
- Manual Order Entry
- Execution History

### 7.1 | CSV UPLOAD

The CSV upload interface allows users to add new retail records and automatically trigger the ETL pipeline.

#### Features

- Upload individual datasets or all four source datasets.
- Support drag-and-drop CSV file selection.
- Validate CSV structure and required columns.
- Detect missing values and duplicate records.
- Validate primary keys and foreign key relationships.
- Append validated records to existing source datasets.
- Automatically execute the ETL pipeline.
- Update the MySQL database.
- Display execution status, duration, and record count.

#### Interface Preview

<div align="center">

<img src="./screenshots/csv_upload.png" alt="CSV Upload Interface" width="75%">

</div>

*CSV upload interface with four selected source files before pipeline execution.*

---

### 7.2 | MANUAL ORDER ENTRY

The manual order interface allows users to create new retail sales orders through a web form.

| Input Field | Description |
|:---|:---|
| Customer ID | Existing customer identifier |
| Product ID | Existing product identifier |
| Order Date | Transaction date |
| Quantity | Number of products |
| Unit Price | Selling price per unit |
| Discount Percentage | Applied discount |
| Payment Method | Selected payment option |

#### Automated Processing

- Validate customer and product identifiers.
- Generate new order and order item IDs.
- Calculate gross sales and discount amounts.
- Calculate net sales, total cost, and profit.
- Update the source CSV datasets.
- Execute the ETL pipeline.
- Load updated records into MySQL.

#### Interface Preview

<div align="center">

<img src="./screenshots/manual_order.png" alt="Manual Order Entry Interface" width="75%">

</div>

*Manual order entry form with sample transaction details before submission.*

---

### 7.3 | EXECUTION HISTORY

The execution history interface allows users to monitor previous CSV uploads and manual order requests.

| Field | Description |
|:---|:---|
| Date & Time | History recording timestamp |
| Execution Type | CSV Upload or Manual Order |
| Status | Success or Failed |
| Total Records | Final processed record count |
| Execution Time | Processing duration |
| Message | Execution details or error message |

#### Interface Preview

<div align="center">

<img src="./screenshots/execution_history.png" alt="Execution History Interface" width="90%">

</div>

*Execution history displaying successful processing results and a rejected request used to test error handling.*

Previous successful executions were imported into the execution history using verified results and pipeline completion timestamps.

Scheduled ETL executions are monitored separately through pipeline logs.

---

### 7.4 | ERROR HANDLING

- Rejects missing or invalid CSV files.
- Rejects duplicate identifiers.
- Validates relationships between datasets.
- Validates manual order inputs.
- Prevents overlapping pipeline executions.
- Records failed web requests.
- Restores backed-up CSV files when processing fails.

Database status must be verified if a failure occurs during or after database loading.

Automatic database rollback is not implemented.

---

## 08 | SYSTEM TESTING

### Functional Testing

| Test Scenario | Result | Final Records |
|:---|:---:|---:|
| Initial ETL Processing | Passed | 1,500,000 |
| Scheduled ETL Execution | Passed | 1,500,000 |
| CSV Upload | Passed | 1,500,010 |
| Manual Order Entry | Passed | 1,500,011 |
| Missing CSV Validation | Passed | No Change |
| Execution History API | Passed | - |
| Failed Request History | Passed | No Change |
| Power BI Refresh | Passed | Updated |

### Execution Performance

| Execution Type | Status | Duration |
|:---|:---:|---:|
| CSV Upload | Success | 14.28 minutes |
| Manual Order | Success | 14.63 minutes |
| Empty CSV Upload Request | Rejected | Less than 1 minute |

Execution times are based on local testing.

Successful request durations include validation, backups, data preparation, ETL processing, and database loading.

The current implementation uses full batch processing rather than incremental loading.

### Manual Order Test

| Metric | Value |
|:---|:---|
| Order ID | 1000011 |
| Customer ID | 1 |
| Product ID | 1 |
| Quantity | 2 |
| Unit Price | 15,000 |
| Discount | 10% |
| Net Sales | 27,000 |
| Profit | 26,177.24 |
| Payment Method | UPI |

The new order was successfully verified in MySQL.

Updated order and customer counts were reflected in the refreshed Power BI dashboard.

---

## 09 | SQL BUSINESS ANALYSIS

SQL queries were developed to analyze:

- Total sales, profit, orders, and customers.
- Monthly and yearly sales trends.
- Product and category performance.
- Customer segment performance.
- Payment methods and order status.
- Monthly running sales totals.
- Month-over-month sales growth.

### Analysis Files

| File | Description |
|:---|:---|
| [SQL Analysis](./retail_sales_analysis.sql) | SQL queries for business insights |
| [EDA Notebook](./notebooks/retail_sales_analysis.ipynb) | Data cleaning, exploratory analysis, and visualization |

---

## 10 | POWER BI DASHBOARD

### BUSINESS PERFORMANCE OVERVIEW

<div align="center">

| TOTAL SALES | TOTAL PROFIT | TOTAL ORDERS |
|:---:|:---:|:---:|
| **17.34 B** | **2.46 B** | **1,000,011** |

| TOTAL CUSTOMERS | PROFIT MARGIN |
|:---:|:---:|
| **50,010** | **14.2%** |

</div>

### Dashboard Preview

<div align="center">

<img src="./screenshots/dashboard.png" alt="Retail Sales Analytics Power BI Dashboard" width="100%">

</div>

*Dashboard snapshot after the verified CSV upload, manual order processing, and MySQL data refresh.*

### Dashboard Visualizations

| Visualization | Business Purpose |
|:---|:---|
| Monthly Sales Trend | Analyze monthly sales performance |
| Sales Distribution by Category | Identify category contribution |
| Top 5 States by Sales | Identify leading sales regions |
| Sales by Customer Segment | Compare customer segment revenue |
| Profit Margin by Customer Segment | Compare segment profitability |
| Profit by Category | Identify profitable categories |
| Top 5 Products by Sales | Identify leading products |

### Interactive Filters

- Month
- State
- Category
- Year

### Key Business Findings

- Consumer customers contributed the highest sales.
- Electronics was the highest revenue-generating category.
- Electronics contributed approximately 20.4% of total sales.
- UPI was the leading payment method in the initial sales analysis.
- The overall profit margin was approximately 14.2%.

The monthly sales chart combines sales by calendar month across the selected years. Comparisons should consider incomplete periods in the source data.

The dashboard is connected to MySQL and can be manually refreshed after the ETL pipeline updates the database.

---

## 11 | PROJECT STRUCTURE

```text
Retail_Sales_Analytics/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- backup/
|   |-- uploads/
|   |-- test_upload/
|
|-- demo/
|   |-- retail_sales_demo.mp4
|
|-- logs/
|   |-- execution_history.json
|   |-- pipeline logs
|
|-- notebooks/
|   |-- retail_sales_analysis.ipynb
|
|-- scripts/
|   |-- etl_pipeline.py
|   |-- load_to_mysql.py
|   |-- run_pipeline.py
|   |-- validate_upload.py
|   |-- process_upload.py
|   |-- manual_order.py
|   |-- execution_history.py
|   |-- generate_test_data.py
|
|-- screenshots/
|   |-- csv_upload.png
|   |-- manual_order.png
|   |-- execution_history.png
|   |-- dashboard.png
|
|-- static/
|   |-- style.css
|   |-- script.js
|
|-- templates/
|   |-- index.html
|
|-- app.py
|-- .env
|-- .gitignore
|-- requirements.txt
|-- README.md
|-- retail_sales_analysis.sql
|-- retail_sales.pbix
|-- Retail_sales_dashboard.png
|-- ETL_Automation_Proof.png
```

This represents the local project structure.

Large datasets, database credentials, backups, execution logs, and the Power BI source file are kept locally and are not included in the public repository.

---

## 12 | HOW TO RUN THE PROJECT

### Prerequisites

- Python
- MySQL Server
- Power BI Desktop
- Compatible source CSV datasets
- Windows Task Scheduler (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Yuktajambhale/Retail-Sales-Analytics-ETL-Automation.git

cd Retail-Sales-Analytics-ETL-Automation
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure MySQL

Create a local `.env` file:

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=retail_sales_db
```

Create the required MySQL database and initialize the `sales_data` table with the appropriate schema before running the staging-table replacement workflow.

Ensure that the MySQL service is running.

### Step 4: Configure Source Data

Place compatible source CSV files inside the `data/raw/` directory.

```text
data/raw/
|-- customers.csv
|-- products.csv
|-- orders.csv
|-- order_items.csv
```

The large synthetic source datasets are not distributed with this repository.

### Step 5: Run the ETL Pipeline

```bash
python scripts/run_pipeline.py
```

### Step 6: Start the Web Application

```bash
python app.py
```

Open the following URL in a browser:

```text
http://127.0.0.1:5001
```

The application uses the Flask development server and is intended for local demonstration.

### Step 7: Generate Test Data

```bash
python scripts/generate_test_data.py
```

The script generates new test records using the existing source datasets.

Generated files are stored inside:

```text
data/test_upload/
```

These files can be uploaded through the Retail Data Portal.

### Step 8: Verify Results

- Check pipeline execution logs.
- Verify the record count in MySQL.
- Execute SQL analysis queries.
- Test CSV upload and manual order entry.
- Review execution history.
- Connect Power BI to MySQL and refresh the dashboard.

These instructions describe the local development setup. A fresh installation requires compatible source datasets and database initialization.

---

## 13 | CURRENT SCOPE & FUTURE ENHANCEMENTS

### Current Scope

- Automated batch ETL processing
- Large dataset processing
- MySQL staging-table replacement
- Flask web application
- CSV upload and manual order entry
- Execution history and error handling
- Daily scheduled ETL execution
- Manual Power BI refresh

### Future Enhancements

- Incremental data processing
- Real-time streaming using Apache Kafka
- Automated Power BI refresh
- Automatic database rollback
- Cloud deployment
- User authentication
- Centralized monitoring and alerts

---

## 14 | SKILLS DEMONSTRATED

<div align="center">

![ETL](https://img.shields.io/badge/ETL_Development-1E40AF?style=flat-square)
![Automation](https://img.shields.io/badge/Data_Automation-087F8C?style=flat-square)
![SQL](https://img.shields.io/badge/SQL_Analytics-1E40AF?style=flat-square)
![Validation](https://img.shields.io/badge/Data_Validation-087F8C?style=flat-square)
![BI](https://img.shields.io/badge/Business_Intelligence-1E40AF?style=flat-square)
![Flask](https://img.shields.io/badge/Flask_Development-087F8C?style=flat-square)
![API](https://img.shields.io/badge/API_Development-1E40AF?style=flat-square)
![Error](https://img.shields.io/badge/Error_Handling-087F8C?style=flat-square)
![Database](https://img.shields.io/badge/Database_Integration-1E40AF?style=flat-square)
![Visualization](https://img.shields.io/badge/Data_Visualization-087F8C?style=flat-square)

</div>

---

<div align="center">

## AUTHOR

### Yukta Jambhale

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Yuktajambhale)

[![Portfolio](https://img.shields.io/badge/Portfolio-1E40AF?style=for-the-badge&logo=googlechrome&logoColor=white)](https://yuktajambhale.github.io)

---

**Retail Sales Analytics & ETL Automation**

*From Raw Data to Business Insights*

</div>
