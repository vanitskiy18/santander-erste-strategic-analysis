import pandas as pd
from pathlib import Path
import numpy as np
from configuration.database import engine

BASE_DIR = Path(__file__).resolve().parent.parent


# -------------------------------
# Santander Group Data Processing
# -------------------------------

# Source: Santander Group — Financial Report 2024
# https://www.santander.com/en/shareholders-and-investors/financial-and-economic-information/quarterly-results
#
# Worksheet: RCB_by_country_EUR.
# Period: 2023Q1–2024Q4.
# Countries: Spain, United Kingdom, Mexico and Brazil.
# Original financial values in EUR million.
#
# Quarterly financial values and annual changes are
# reported by Santander Group.
# Data extraction, cleaning and transformation by the author.

# Load Santander Group country-level data in EUR
df_1 = pd.read_excel( BASE_DIR / 'data' / 'santander' / 'santander_financial_report_2024.xlsx',
                      sheet_name = 'RCB_by_country_EUR', header = None)

# Clean metric labels to remove source formatting inconsistencies
df_1[1] = df_1[1].astype(str).str.strip().str.lstrip("'")

# Metrics used to compare Santander's geographic scale, profitability and growth
metrics = ['Profit before tax', 'Net loans and advances to customers', 'Customer deposits']

# Countries available in Santander's country-level RCB reporting
country_codes = ['ES', 'GB', 'MX', 'BR']
countries = ['Spain', 'UK', 'Mexico', 'Brazil']

# Standardized quarterly labels used across all country datasets
periods = [f'{year}Q{quarter}' for year in [2023,2024] for quarter in range(1,5)]

santander_changes_parts = []
santander_dynamic_parts = []

# Extract annual changes and quarterly dynamics for each Santander market
for i in range(len(country_codes)):
    # Extract Santander-reported 2024 vs 2023 changes for selected metrics
    country_changes_info = df_1.loc[
        df_1[df_1[1].str.endswith(countries[i])].index[0]:
        df_1[df_1[1].str.endswith(countries[i])].index[1],
        [1,4,5]].loc[df_1[1].isin(metrics)].copy()

    country_changes_info.columns = ['metric', 'absolute_change', 'pct_change']
    country_changes_info['country_code'] = country_codes[i]
    country_changes_info['country'] = countries[i]

    santander_changes_parts.append(country_changes_info)

    # Extract quarterly observations from each country's detailed reporting block

    # The final country block extends to the end of the worksheet
    if i==len(country_codes)-1:
        country_dynamic_info = df_1.loc[
        df_1[df_1[1].str.endswith(countries[i])].index[1]:,
        1:9].loc[df_1[1].isin(metrics)].copy()

    else:
        country_dynamic_info = df_1.loc[
        df_1[df_1[1].str.endswith(countries[i])].index[1]:
        df_1[df_1[1].str.endswith(countries[i+1])].index[0],
        1:9].loc[df_1[1].isin(metrics)].copy()

    # Standardize column names and attach country metadata
    country_dynamic_info.columns = ['metric'] + periods
    country_dynamic_info['country_code'] = country_codes[i]
    country_dynamic_info['country'] = countries[i]

    santander_dynamic_parts.append(country_dynamic_info)

# Combine country-level change data into one dataset
santander_changes_df = pd.concat(santander_changes_parts, ignore_index=True)

# Combine quarterly country data and convert from wide to long format
santander_dynamic_df = pd.concat(santander_dynamic_parts, ignore_index=True).melt(
    id_vars = ['country', 'country_code', 'metric'],
    var_name = 'period',
    value_name = 'value')


# --------------------------------------
# Santander Bank Polska Data Processing
# --------------------------------------

# Source: Santander Bank Polska — Financial Data 2024
# Published in the Investor Relations section of Erste Bank Polska.
# https://www.erste.pl/relacje-inwestorskie/sprawozdanie-finansowe
#
# Worksheets: P&L (Profit and Loss) and BS (Balance Sheet).
# Period: 2023Q1–2024Q4.
# Original financial values in PLN thousand.
#
# Data extraction, standardisation, currency conversion
# and calculation of annual absolute and percentage
# changes by the author.

# Load Polish Santander Bank Polska data from separate P&L and balance-sheet sheets
dfs_poland = pd.read_excel(BASE_DIR / 'data' / 'erste_pl' / 'erste_pl_dane_finansowe_2024.xlsx',
                           sheet_name = ['P&L', 'BS'], header = None)

# Source-specific metric names used in the Polish financial statements
metrics_pl = ['Profit before tax', 'Loans and advances to customers, incl.:', 'Deposits from customers']

# Extract quarterly Profit before tax from the P&L sheet
poland_dynamic_part_1 = dfs_poland['P&L'].loc[
        dfs_poland['P&L'][1].isin(metrics_pl),
        dfs_poland['P&L'].isin([f'{quarter}Q {year}' for year in [2023, 2024] for quarter in range(1,5)]).any(axis=0)]

# Extract quarterly loans and deposits from the balance-sheet sheet
poland_dynamic_part_2 = dfs_poland['BS'].loc[dfs_poland['BS'][3].isin(metrics_pl)].iloc[:, -8:]

poland_dynamic_part_1.columns = periods
poland_dynamic_part_2.columns = periods

poland_dynamic_df = pd.concat([poland_dynamic_part_1, poland_dynamic_part_2], ignore_index=True)

# Replace source-specific Polish labels with standardized metric names
poland_dynamic_df['metric'] = metrics

# Convert Polish quarterly data from wide to long format
poland_dynamic_df = poland_dynamic_df.melt(
    id_vars = 'metric',
    var_name = 'period',
    value_name = 'value')

# EUR/PLN quarter-end exchange rates used to convert Polish values
# from PLN thousand to EUR million.
# Source: National Bank of Poland (NBP) — https://api.nbp.pl/
# Table A — official average exchange rates.
#
# For each quarter, the last published daily rate is used.
# The rates correspond respectively to:
# 2023Q1 — 31 Mar 2023
# 2023Q2 — 30 Jun 2023
# 2023Q3 — 29 Sep 2023
# 2023Q4 — 29 Dec 2023
# 2024Q1 — 29 Mar 2024
# 2024Q2 — 28 Jun 2024
# 2024Q3 — 30 Sep 2024
# 2024Q4 — 31 Dec 2024
exchange_rates = [4.6755, 4.4503, 4.6356, 4.3480, 4.3009, 4.3130, 4.2791, 4.2730]

# Convert Polish values from PLN thousand to EUR million
for i in range(len(exchange_rates)):
    poland_dynamic_df.loc[
        poland_dynamic_df['period']==periods[i], 'value'] /= (exchange_rates[i]*1000)

# Add standardized country metadata and derive reporting year from the period
poland_dynamic_df['country_code'] = 'PL'
poland_dynamic_df['country'] = 'Poland'
poland_dynamic_df['year'] = np.where(poland_dynamic_df['period'].str.contains(r'^2023'), '2023', '2024')

# Calculate Poland's 2024 vs 2023 changes using metric-specific methodology:
# Profit before tax is compared on a full-year basis,
# while loans and deposits are compared as year-end balance-sheet values.
# Unlike the annual changes extracted directly from
# Santander Group's reporting for the other four countries,
# Poland's annual absolute and percentage changes are
# independently calculated by the author using quarterly
# financial data published by Santander Bank Polska.
absolute_changes = []
pct_changes = []

for i in metrics:
    if i == 'Profit before tax':
        # Sum quarterly flow values to obtain annual Profit before tax
        metric_2023 = poland_dynamic_df[
            (poland_dynamic_df['year'] == '2023') & (poland_dynamic_df['metric'] == i)
        ]['value'].sum()

        metric_2024 = poland_dynamic_df[
            (poland_dynamic_df['year'] == '2024') & (poland_dynamic_df['metric'] == i)
        ]['value'].sum()

    else:
        # Compare year-end stock values for loans and deposits
        metric_2023 = poland_dynamic_df[
            (poland_dynamic_df['period'] == '2023Q4') & (poland_dynamic_df['metric'] == i)
        ]['value'].iloc[0]

        metric_2024 = poland_dynamic_df[
            (poland_dynamic_df['period'] == '2024Q4') & (poland_dynamic_df['metric'] == i)
        ]['value'].iloc[0]

    # Calculate absolute and percentage change for each metric
    absolute_changes.append(metric_2024 - metric_2023)
    pct_changes.append((metric_2024/metric_2023 - 1) * 100)

# Store calculated Polish changes in the same structure as Santander country data
poland_changes_df = pd.DataFrame({
    'metric': metrics,
    'absolute_change': absolute_changes,
    'pct_change': pct_changes
})

poland_changes_df['country_code'] = 'PL'
poland_changes_df['country'] = 'Poland'

# Combine Poland with Santander's other major country markets
santander_dynamic = pd.concat([santander_dynamic_df, poland_dynamic_df.iloc[:, :-1]], ignore_index=True)
santander_changes = pd.concat([santander_changes_df, poland_changes_df], ignore_index=True)


# -------------------------------
# Load processed data into MySQL
# -------------------------------


# Load standardized quarterly dynamics into MySQL
santander_dynamic.to_sql(
    'santander_dynamic',
    con = engine,
    index = False,
    if_exists = 'append'
)

# Load 2024 vs 2023 metric changes into MySQL
santander_changes.to_sql(
    'santander_changes',
    con = engine,
    index = False,
    if_exists = 'append'
)