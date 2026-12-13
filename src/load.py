
from src.config import OUTPUT_FILE
from src.utils import write_log, get_connection

def load(df):

    # Export data to CSV
    df.to_csv(OUTPUT_FILE, index=False)

    # Select columns in SQL table order
    columns = [
        'rank',
        'bank_name',
        'market_cap_usd_bn',
        'market_cap_inr_bn',
        'market_cap_gbp_bn',
        'market_cap_eur_bn'
    ]

    data = list(
        df[columns].itertuples(index=False, name=None)
    )

    # Connect to SQL Server
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Clear previous pipeline results
        cursor.execute("TRUNCATE TABLE dbo.global_banks_market_cap")

        # Insert records
        insert_query = """
            INSERT INTO dbo.global_banks_market_cap
            (rank, bank_name, market_cap_usd_bn,
             market_cap_inr_bn, market_cap_gbp_bn, market_cap_eur_bn)
            VALUES (?, ?, ?, ?, ?, ?)
        """

        cursor.executemany(insert_query, data)

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    write_log('Step3: Loading Completed')