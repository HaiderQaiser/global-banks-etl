
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
INPUT_DIR = BASE_DIR / 'data' / 'input'
OUTPUT_DIR = BASE_DIR / 'data' / 'output'

# Files
EXCHANGE_RATE_FILE = INPUT_DIR / 'exchange_rate.csv'
OUTPUT_FILE = OUTPUT_DIR / 'global_banks_market_cap.csv'
LOG_FILE = BASE_DIR / 'logs' / 'log_history.log'

# Create directories if they don't exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

# Data source
URL = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
TABLE_HEADING = 'By market capitalization'

# SQL Server configuration
SERVER_NAME = 'HAIDERs-LAPTOP'
DATABASE_NAME = 'global_banks_db'
DRIVER = 'ODBC Driver 17 for SQL Server'