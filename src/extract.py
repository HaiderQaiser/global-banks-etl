
import requests
import pandas as pd
from bs4 import BeautifulSoup
from io import StringIO
from src.utils import write_log

def get_data(url, t_heading):
    
    # Send HTTP request
    response = requests.get(
        url,
        headers={'User-Agent': 'Mozilla/5.0'},
        timeout=30
    )
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, 'html.parser')

    # Locate required table
    heading = soup.find('span', string=t_heading)

    if heading is None:
        raise ValueError(f"Heading not found: {t_heading}")

    table = heading.find_next('table')

    # Convert HTML table into DataFrame
    df = pd.read_html(StringIO(str(table)))[0]

    write_log('Step1: Extraction Completed')

    return df