import pandas as pd
from configuration.database import engine


# -----------------------------
# Eurostat python_data_processing
# -----------------------------

# Source: Eurostat — GDP and main components (nama_10_gdp)
# https://ec.europa.eu/eurostat/en/web/products-datasets/-/NAMA_10_GDP
#
# Indicator: Real GDP growth (percentage change on previous year).
# Period: 2019–2024.
# Original data provided by Eurostat.
# Data selection, cleaning and transformation by the author.

# Load raw Eurostat GDP data from TSV
df = pd.read_csv('data/eurostat/eurostat_gdp.tsv', sep='\t')

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Split Eurostat dimension column into separate variables
df[['freq','unit','na_item','geo']] = df.iloc[:,0].str.split(',', expand=True)

# Countries included in Part 1 of the analysis
country_codes = ['PL', 'AT', 'CZ', 'SK', 'RO', 'HU', 'HR']

# Keep only real GDP growth (percentage change on previous year)
# for the selected countries
gdp = df[(df['unit']=='CLV_PCH_PRE') & (df['na_item']=='B1GQ') & (df['geo'].isin(country_codes))]

# Restrict the analysis to the pre-transaction period 2019-2024
years = [str(year) for year in range(2019, 2025)]
gdp = gdp[["geo"] + years]

# Convert data from wide format to long format
gdp = gdp.melt(id_vars="geo",var_name="year",value_name="real_gdp_growth")

# Extract numeric values from Eurostat observations
# and remove flags such as "p" or "e"
gdp["real_gdp_growth"] = (
    gdp["real_gdp_growth"]
    .str.extract(r"(-?\d+(?:\.\d+)?)")[0]
    .astype(float)
)

# Prepare final column names and data types for SQL
gdp["year"] = gdp["year"].astype(int)
gdp = (
    gdp
    .rename(columns={"geo": "country_code"})
    .sort_values(["country_code", "year"])
    .reset_index(drop=True)
)


# -----------------------------
# ECB python_data_processing
# -----------------------------

# Source: European Central Bank (ECB) — ECB Data Portal
# https://data.ecb.europa.eu/
#
# Consolidated Banking Data (CBD2):
# https://data.ecb.europa.eu/data/datasets/CBD2
# Indicators: Return on Assets (ROA) and Return on Equity (ROE).
#
# MFI Interest Rate Statistics (MIR):
# https://data.ecb.europa.eu/data/datasets/MIR
# Indicators: Household housing loan and deposit interest rates.
#
# Period: 2019–2024.
# Original data provided by the ECB.
# Data selection, cleaning and transformation by the author.

from pathlib import Path

# Folder containing country-level ECB datasets
ecb_path = Path("data/ecb")

# Select only the four groups of ECB indicators used in Part 1
ecb_files = (
    list(ecb_path.glob("ecb_loans_*.csv")) +
    list(ecb_path.glob("ecb_deposits_*.csv")) +
    list(ecb_path.glob("ecb_roa_*.csv")) +
    list(ecb_path.glob("ecb_roe_*.csv"))
)

# Store cleaned DataFrames before combining them
ecb_data = []

for file in ecb_files:
    # Load one ECB time series
    df_ecb = pd.read_csv(file)

    # Extract metric and country code from the file name
    # Example: ecb_loans_pl.csv -> metric = loans, country_code = PL
    parts = file.stem.split("_")
    metric = parts[1]
    country_code = parts[2].upper()

    # Extract year from monthly or quarterly TIME PERIOD
    df_ecb["year"] = df_ecb["TIME PERIOD"].astype(str).str[:4].astype(int)

    # Restrict observations to 2019-2024
    df_ecb = df_ecb[
        df_ecb["year"].between(2019, 2024)
    ]

    # Add identifiers that will remain after all files are combined
    df_ecb["metric"] = metric
    df_ecb["country_code"] = country_code

    # Identify the ECB value column.
    # Each source file contains one indicator column in addition
    # to the standard metadata columns.
    value_column = [
        col for col in df_ecb.columns
        if col not in ["DATE", "TIME PERIOD", "year", "metric", "country_code"]
    ][0]

    # Standardize all ECB datasets to the same structure
    df_ecb = df_ecb[
        ["TIME PERIOD", value_column, "year", "metric", "country_code"]
    ].rename(
        columns={
            "TIME PERIOD": "period",
            value_column: "value"
        }
    )

    # Add the cleaned dataset to the list
    ecb_data.append(df_ecb)

# Combine all 28 country-metric time series into one long table
ecb = pd.concat(ecb_data, ignore_index=True)


# -----------------------------
# Load processed data into MySQL
# -----------------------------


gdp.to_sql(
    'gdp',
    con=engine,
    if_exists='append',
    index=False
)

ecb.to_sql(
    'ecb',
    con=engine,
    if_exists='append',
    index=False
)