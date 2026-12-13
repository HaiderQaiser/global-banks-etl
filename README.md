# Global Banks Market Capitalization ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that extracts the top 10 banks by market capitalization from an archived Wikipedia page, transforms their market capitalization into multiple currencies, and loads the results into Microsoft SQL Server and a CSV file.

## Project Overview

This project demonstrates a simple end-to-end ETL workflow using Python.

The pipeline performs three main operations:

1. **Extract:** Scrapes bank market capitalization data from Wikipedia using Requests and BeautifulSoup.
2. **Transform:** Cleans column names and converts market capitalization from USD into INR, GBP, and EUR using exchange rates stored in a CSV file.
3. **Load:** Exports the transformed data to CSV and inserts records into Microsoft SQL Server using pyodbc.

A separate query module verifies the loaded records.

## Architecture

The pipeline follows this workflow:

`Wikipedia → Extract → Transform → Load → CSV + SQL Server → Verification`

![ETL Architecture Diagram](docs/architecture_diagram.png)

*Architecture diagram illustrating the complete ETL workflow.*

## Project Structure

```text
global-banks-etl/
├── .venv/
├── data/
│   ├── input/
│   │   └── exchange_rate.csv
│   └── output/
│       └── global_banks_market_cap.csv
├── logs/
│   └── log_history.log
├── notebooks/
│   └── global_banks_etl.ipynb
├── sql/
│   └── 01_table_creation.sql
├── src/
│   ├── __pycache__/
│   ├── config.py
│   ├── extract.py
│   ├── load.py
│   ├── main.py
│   ├── query_db.py
│   ├── transform.py
│   └── utils.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies Used

- **Python** – Main programming language.
- **Requests** – Sending HTTP requests to retrieve webpage content.
- **BeautifulSoup** – Parsing HTML and locating the required table.
- **Pandas** – Data extraction, transformation, and CSV handling.
- **lxml** – HTML table parsing support.
- **pyodbc** – Connecting Python to Microsoft SQL Server.
- **Microsoft SQL Server** – Storing transformed bank data.
- **Git & GitHub** – Version control and project management.

## Data Sources

### 1. Bank Market Capitalization

Source: [Wikipedia – List of largest banks](https://en.wikipedia.org/wiki/List_of_largest_banks)

The project uses an archived snapshot dated **September 8, 2023**, rather than live market data.

### 2. Currency Exchange Rates

Source file: `data/input/exchange_rate.csv`

Example:

| Currency | Rate |
|---|---:|
| EUR | 0.97 |
| GBP | 0.80 |
| INR | 85 |

These are fixed rates supplied through the input CSV. They are not live exchange rates.

## ETL Workflow

### 1. Extraction

- Send an HTTP request to the archived Wikipedia page.
- Parse the HTML response using BeautifulSoup.
- Locate the table under the heading "By market capitalization".
- Convert the HTML table into a Pandas DataFrame.
- Record extraction status in the log file.

### 2. Transformation

- Rename source columns into standardized names.
- Read currency exchange rates from the input CSV.
- Calculate market capitalization in INR, GBP, and EUR.
- Return the transformed DataFrame.

**Conversion formula:**

`Market Capitalization (Target Currency) = Market Capitalization (USD) × Exchange Rate`

### 3. Loading

- Export the transformed DataFrame to `data/output/global_banks_market_cap.csv`.
- Convert DataFrame records into tuples.
- Connect to Microsoft SQL Server using pyodbc.
- Insert records into `global_banks_market_cap`.
- Commit the database transaction.

### 4. Verification

- Execute a SQL SELECT query through Python.
- Fetch and display the inserted records.
- Record query completion in the log file.

## Setup and Installation

### Prerequisites

- Python installed.
- Microsoft SQL Server.
- SQL Server ODBC Driver 17.
- A SQL Server database and target table configured for this project.

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Global-Banks-ETL
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure SQL Server

Open `src/config.py` and update the following values according to your SQL Server environment:

- `SERVER_NAME`
- `DATABASE_NAME`
- `DRIVER`

The current implementation uses Windows Trusted Connection authentication.

Ensure the target database and `dbo.global_banks_market_cap` table exist with the expected columns.

### 5. Run the Pipeline

From the project root directory:

```bash
python -m src.main
```

## Output

The pipeline generates:

- **CSV file:** `data/output/global_banks_market_cap.csv`
- **Log file:** `logs/log_history.log`
- **SQL Server table:** `dbo.global_banks_market_cap`

The SQL table stores the following fields:

| Column | Description |
|---|---|
| rank | Bank ranking |
| bank_name | Bank name |
| market_cap_usd_bn | Market capitalization in USD |
| market_cap_inr_bn | Market capitalization in INR |
| market_cap_gbp_bn | Market capitalization in GBP |
| market_cap_eur_bn | Market capitalization in EUR |

## Important Notes

- The Wikipedia data comes from an archived 2023 snapshot.
- Currency exchange rates are fixed values from the input CSV.
- The loading process uses `TRUNCATE TABLE` before inserting records. Each execution replaces the existing contents of the target table.
- SQL Server connection settings must be configured for the machine running the project.

## Author

**Muhammad Haider Qaiser**

GitHub: [HaiderQaiser](https://github.com/HaiderQaiser)

---

*This project was developed as a hands-on learning exercise in Python, web scraping, data transformation, ETL pipelines, and SQL Server integration.*