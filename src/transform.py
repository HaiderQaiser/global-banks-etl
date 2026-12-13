
import pandas as pd
from src.config import EXCHANGE_RATE_FILE
from src.utils import write_log


def clean(df):

    # Rename columns
    df = df.rename(columns={
        'Rank': 'rank',
        'Bank name': 'bank_name',
        'Market cap (US$ billion)': 'market_cap_usd_bn'
    })

    # Read exchange rates
    exchange_rate_df = pd.read_csv(EXCHANGE_RATE_FILE)

    # Create currency-rate mapping
    rates = dict(zip(
        exchange_rate_df['Currency'],
        exchange_rate_df['Rate']
    ))

    # Currency conversion
    df['market_cap_inr_bn'] = df['market_cap_usd_bn'] * rates['INR']
    df['market_cap_gbp_bn'] = df['market_cap_usd_bn'] * rates['GBP']
    df['market_cap_eur_bn'] = df['market_cap_usd_bn'] * rates['EUR']

    write_log('Step2: Transformation Completed')

    return df