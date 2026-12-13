
from datetime import datetime
import pyodbc

from src.config import LOG_FILE, SERVER_NAME, DATABASE_NAME, DRIVER


def write_log(msg):
    """Write execution messages to log file."""

    with open(LOG_FILE, 'a') as f:
        f.write(f"{datetime.now()}: {msg}\n")


def get_connection():
    """Establish SQL Server connection."""

    connection_string = (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER_NAME};"
        f"DATABASE={DATABASE_NAME};"
        f"Trusted_Connection=yes;"
    )

    return pyodbc.connect(connection_string)