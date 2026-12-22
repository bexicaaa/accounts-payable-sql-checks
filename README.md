# Accounts Payable – SQL Data Quality Checks

A beginner-friendly Python and SQL project that simulates accounting data quality checks in an accounts payable process.

The project uses a SQLite database containing suppliers, invoices, and invoice line items. It executes SQL queries to identify common data inconsistencies and exports the results into a structured Excel report.

## Project Overview

In accounting, data quality is essential. Incorrect invoice records, duplicate invoices, missing supplier information, and mismatched amounts can lead to reporting errors and processing issues.

This project automates the identification of these inconsistencies using SQL and Python.

## Key Features

- Generates a SQLite database with synthetic accounting data.
- Creates relational tables for suppliers, invoices, and invoice line items.
- Identifies duplicate invoice numbers.
- Detects invoices without assigned suppliers.
- Checks whether invoice totals match the sum of their line items.
- Identifies suppliers with missing OIB numbers.
- Detects invoices without line items.
- Generates monthly expense summaries and cumulative totals.
- Executes all SQL checks automatically using Python.
- Exports query results into a multi-sheet Excel report.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Database generation and query automation |
| SQL | Data validation and quality checks |
| SQLite | Relational database |
| Pandas | Query execution and data processing |
| OpenPyXL | Excel report generation |
| PyCharm | Development environment |
| Git & GitHub | Version control |

## Database Structure

The database consists of three relational tables:

- **dobavljaci (Suppliers)** – supplier information, including name and OIB.
- **racuni (Invoices)** – invoice numbers, supplier references, dates, and total amounts.
- **stavke_racuna (Invoice Line Items)** – individual descriptions and amounts associated with each invoice.

## SQL Data Quality Checks

The project includes six SQL queries:

| SQL Query | Purpose | SQL Concepts |
|---|---|---|
| 01 – Invoices without suppliers | Identifies invoices without an assigned supplier | LEFT JOIN |
| 02 – Duplicate invoice numbers | Detects duplicate invoice records | GROUP BY, HAVING |
| 03 – Invoice total mismatches | Compares invoice totals with the sum of line items | CTE, JOIN, SUM |
| 04 – Suppliers without OIB | Finds suppliers with missing OIB numbers | WHERE, IS NULL |
| 05 – Invoices without line items | Identifies invoices without associated items | NOT EXISTS |
| 06 – Monthly overview | Calculates monthly and cumulative invoice totals | GROUP BY, Window Functions |

## Project Structure

```text
accounts-payable-sql-checks/
│
├── data/
│   └── racuni.db
│
├── sql/
│   ├── 01_racuni_bez_dobavljaca.sql
│   ├── 02_duplikati_broja_racuna.sql
│   ├── 03_zbroj_stavki_ne_odgovara.sql
│   ├── 04_dobavljaci_bez_oib.sql
│   ├── 05_racuni_bez_stavki.sql
│   └── 06_mjesecni_pregled.sql
│
├── src/
│   ├── __init__.py
│   ├── generate_db.py
│   └── run_checks.py
│
├── output/
│   └── sql_provjere.xlsx
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/accounts-payable-sql-checks.git

cd accounts-payable-sql-checks
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate the database

```bash
python src/generate_db.py
```

This creates a SQLite database populated with synthetic accounting data, including intentionally introduced data inconsistencies.

### 5. Run SQL checks

```bash
python src/run_checks.py
```

The script executes all SQL queries and exports the results into:

```text
output/sql_provjere.xlsx
```

Each SQL check is saved in a separate Excel worksheet.

## Example Results

The project was tested against a dataset containing 43 invoices.

| Data quality check | Issues detected |
|---|---:|
| Invoices without suppliers | 1 |
| Duplicate invoice numbers | 1 |
| Invoice total mismatches | 1 |
| Suppliers without OIB | 1 |
| Invoices without line items | 3 |
| Monthly overview | 10 |

The results demonstrate that the SQL queries successfully identify the intentionally introduced inconsistencies.

## Skills Demonstrated

- Writing SQL queries for real-world business scenarios.
- Working with relational databases and table relationships.
- Using JOINs to identify missing relationships.
- Applying aggregations and filtering with GROUP BY and HAVING.
- Using Common Table Expressions (CTEs).
- Applying SQL window functions.
- Automating SQL execution with Python.
- Processing query results with Pandas.
- Generating structured Excel reports.

## Future Improvements

- Add automated unit tests for SQL queries.
- Introduce additional data validation rules.
- Add a Power BI dashboard for financial reporting.
- Support importing invoice data from CSV and Excel files.
- Expand the database to simulate a larger accounting workflow.

---

**Disclaimer:** This project uses entirely synthetic data and is intended for educational and portfolio purposes.
