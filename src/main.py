
from src.config import URL, TABLE_HEADING

from src.extract import get_data
from src.transform import clean
from src.load import load
from src.query_db import query_db

from src.utils import write_log


def main():

    print("Starting ETL Pipeline...")

    # Extract
    extract = get_data(URL, TABLE_HEADING)

    # Transform
    transformed_data = clean(extract)

    # Load
    load(transformed_data)

    # Step 4: Query and verify
    results = query_db()

    print(f"\nTotal records loaded: {len(results)}")
    print("\nETL Pipeline Completed Successfully!")

    write_log('ETL Pipeline Execution Completed')

if __name__ == '__main__':
    main()