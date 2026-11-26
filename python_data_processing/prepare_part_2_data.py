import pandas as pd
from pathlib import Path
from configuration.database import engine

# Define project root directory to make file paths independent of the working directory
BASE_DIR = Path(__file__).resolve().parent.parent


# -----------------------------
# Santander Bank Polska / Poland
# -----------------------------

# Source: Santander Bank Polska — Financial Data 2024
# Published in the Investor Relations section of Erste Bank Polska.
# https://www.erste.pl/relacje-inwestorskie/sprawozdanie-finansowe
#
# Worksheet: BS (Balance Sheet).
# Reporting date: 31 December 2024.
# Original financial values in PLN thousand.
# Data extraction, standardisation and currency conversion
# by the author.

# Load the 2024 balance sheet data for Santander Bank Polska
df_1 = pd.read_excel(
    BASE_DIR / 'data' / 'erste_pl' / 'erste_pl_dane_finansowe_2024.xlsx', sheet_name='BS',
    header=None)

# Metrics used to represent the financial scale of the Polish business
metrics_pl = ['Total assets', 'Total equity', 'Loans and advances to customers, incl.:',
           'Deposits from customers']

# Select the required metrics and their values as of 31 December 2024
poland_2024 = df_1[df_1[3].isin(metrics_pl)][[3,36]].copy().reset_index(drop=True)

poland_2024.columns = ['metric', 'value']

# Convert values from PLN thousand to EUR million using the official
# NBP EUR/PLN exchange rate of 4.2730 on 31 December 2024.
# Source: https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-12-31/
poland_2024['value'] = round(poland_2024['value']/1000/4.2730, 3)

# Standardize the loan metric name to match the Erste datasets
poland_2024['metric'] = poland_2024['metric'].replace(
    'Loans and advances to customers, incl.:',
    'Loans and advances to customers'
)

poland_2024['country_code'] = 'PL'
poland_2024['period']='2024Q4'


# -----------------------------
# Erste Group consolidated data
# -----------------------------

# Source: Erste Group — Annual Report 2024, Key Financials
# https://www.erstegroup.com/en/investors/annualreport2024/downloads
#
# Scope: Consolidated Erste Group financial data.
# Reporting date: 31 December 2024.
# Original financial values in EUR million.
# Data extraction and standardisation by the author.

# Load consolidated Erste Group financial data
df_2=pd.read_excel(BASE_DIR / 'data' / 'erste' / 'erste_key_financials_2024.xlsx', header=None)

metrics = ['Total assets', 'Total equity', 'Loans and advances to customers',
           'Deposits from customers']

# Extract the selected balance-sheet metrics for December 2024
erste_2024 = df_2[df_2[0].isin(metrics)][[0,5]].copy().reset_index(drop=True)

erste_2024.columns = ['metric', 'value']

# Convert formatted Excel values into numeric values
erste_2024['value'] = erste_2024['value'].astype(str).str.replace('.', '').astype(float)

erste_2024['period']  = '2024Q4'


# ---------------------------------------
# Erste local-market data by country
# ---------------------------------------

# Source: Erste Group — Annual Report 2024,
# Key Financials and Operational Data (5 Years)
# https://www.erstegroup.com/en/investors/annualreport2024/downloads
#
# Worksheet: AS T08 (CEE local data).
# Reporting date: 31 December 2024.
# Scope: Erste Group's local banking operations.
# Original financial values in EUR million.
# Data extraction, aggregation and standardisation by the author.

# Load consolidated local-entity data for Erste's individual markets
df_3 = pd.read_excel(BASE_DIR / 'data' / 'erste' / 'erste_key_financials_operational_5_year.xlsx',
                     sheet_name = 'AS T08 (CEE local data)', header = None)

# Country order follows the structure of the source worksheet
country_codes = ['CZ', 'SK', 'RO', 'HU', 'HR', 'RS', 'AT']
countries_data = []

for i in range(len(country_codes)):
    country_data = []

    # Each country occupies a 113-row block in the source worksheet.
    # Austria is the final block, so its range extends to the end of the sheet.
    if i==6:
        erste_countries_data_2024 = df_3.loc[3+113*(i):, [0,12]]
    else:
        erste_countries_data_2024 = df_3.loc[3+113*(i):3+113*(i+1), [0,12]]

    erste_countries_data_2024.columns = ['metric', 'value']

    for j in metrics:
        # Loans and deposits appear in several IFRS accounting categories.
        # All matching rows are therefore summed to obtain the total value
        # of each metric for the respective local market.
        partial_df_country = pd.DataFrame([{
            'metric': j,
            'value': erste_countries_data_2024[
                erste_countries_data_2024['metric'].astype(str).str.contains(f'^{j}')
            ]['value'].sum()
        }])

        country_data.append(partial_df_country)

    # Combine the four selected metrics for the current country
    df_country = pd.concat(country_data)
    df_country['country_code'] = country_codes[i]

    countries_data.append(df_country)

# Combine all Erste local markets into a single dataset
erste_countries_2024 = pd.concat(countries_data)
erste_countries_2024['period'] = '2024Q4'

# Add Santander Bank Polska to the local-market comparison dataset
local_markets_2024 = pd.concat([erste_countries_2024, poland_2024])


# -----------------------------
# Load processed data into MySQL
# -----------------------------


local_markets_2024.to_sql(
    'local_markets_2024',
    con = engine,
    index = False,
    if_exists = 'append'
)

erste_2024.to_sql(
    'erste_2024',
    con = engine,
    index = False,
    if_exists = 'append'
)