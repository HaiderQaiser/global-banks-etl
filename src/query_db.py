
from src.utils import get_connection, write_log

def query_db():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT * FROM dbo.global_banks_market_cap"
        )

        results = cursor.fetchall()

        for row in results:
            print(row)

        write_log('Step4: Database Query Completed')

        return results

    finally:
        cursor.close()
        conn.close()