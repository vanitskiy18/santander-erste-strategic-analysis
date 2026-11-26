
# Data Sources

This document provides detailed information on the data sources
used in the Santander–Erste Strategic Analysis project, including
their analytical application, data processing methodology and
conditions of use.

## Part 1 — Market Attractiveness and Compatibility with Erste Group's Existing Markets

### 1.1 Eurostat

**Dataset:** GDP and main components (nama_10_gdp)

**Source:** [Eurostat Data Browser](https://ec.europa.eu/eurostat/en/web/products-datasets/-/NAMA_10_GDP)

**Local file:** `data/eurostat/eurostat_gdp.tsv`

**Indicators and coverage:**

- Real GDP growth — percentage change on the previous year.
- Frequency: annual.
- Period: 2019–2024.
- Countries: Poland, Austria, Czechia, Slovakia, Romania,
  Hungary and Croatia.
- Unit: `CLV_PCH_PRE`.
- National accounts indicator: `B1GQ`.

**Application:**

- Comparison of real GDP growth dynamics.
- Calculation of average and median GDP growth.
- Assessment of Poland's macroeconomic attractiveness
  relative to Erste Group's existing markets.

**Data processing:**

- Selection of relevant countries, periods and indicators.
- Removal of observation status flags.
- Transformation from wide to long format.
- Calculation of average and median growth rates.
- Integration into the MySQL database.

**Usage conditions:**

Eurostat statistical data may generally be reused with
appropriate acknowledgement of the source, subject to
the exceptions specified in its copyright notice.

[Eurostat Copyright Notice](https://ec.europa.eu/eurostat/help/copyright-notice)

All data processing, calculations and visualisations
presented in this project are the author's own work.

### 1.2 European Central Bank (ECB)

#### Consolidated Banking Data (CBD2)

**Source:** [ECB — Consolidated Banking Data](https://data.ecb.europa.eu/data/datasets/CBD2)

**Local files:**

- `data/ecb/ecb_roa_*.csv`
- `data/ecb/ecb_roe_*.csv`

**Indicators and coverage:**

- Return on Assets (ROA) of domestic banks.
- Return on Equity (ROE) of domestic banks.
- Frequency: quarterly.
- Period: 2019–2024.
- Countries: Poland, Austria, Czechia, Slovakia, Romania,
  Hungary and Croatia.

**Application:**

- Comparison of banking-sector profitability.
- Analysis of historical ROA and ROE dynamics.
- Comparison of the latest available observations
  within the analysed period.

#### MFI Interest Rate Statistics (MIR)

**Source:** [ECB — MFI Interest Rate Statistics](https://data.ecb.europa.eu/data/datasets/MIR)

**Local files:**

- `data/ecb/ecb_loans_*.csv`
- `data/ecb/ecb_deposits_*.csv`

**Indicators and coverage:**

- Bank interest rates on loans to households for house
  purchase.
- Bank interest rates on deposits from households with
  agreed maturity.
- Frequency: monthly, according to the selected series.
- Period: 2019–2024.
- Countries: Poland, Austria, Czechia, Slovakia, Romania,
  Hungary and Croatia.

**Application:**

- Comparison of household lending and deposit rates.
- Analysis of interest rate dynamics across the selected
  banking markets.
- Comparison of the latest available observations
  within the analysed period.
- Assessment of the compatibility of the Polish banking
  environment with Erste Group's existing markets.

#### CBD2 — Statistical Series

All ROA and ROE series refer to domestic banks and
have a quarterly reporting frequency.

| Country | Indicator | ECB Series Key |
|---|---|---|
| Poland | ROA | `CBD2.Q.PL.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Poland | ROE | `CBD2.Q.PL.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Austria | ROA | `CBD2.Q.AT.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Austria | ROE | `CBD2.Q.AT.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Czechia | ROA | `CBD2.Q.CZ.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Czechia | ROE | `CBD2.Q.CZ.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Slovakia | ROA | `CBD2.Q.SK.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Slovakia | ROE | `CBD2.Q.SK.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Romania | ROA | `CBD2.Q.RO.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Romania | ROE | `CBD2.Q.RO.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Hungary | ROA | `CBD2.Q.HU.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Hungary | ROE | `CBD2.Q.HU.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |
| Croatia | ROA | `CBD2.Q.HR.W0.11._Z._Z.A.A.I2004._Z._Z._Z._Z._Z._Z.PC` |
| Croatia | ROE | `CBD2.Q.HR.W0.11._Z._Z.A.A.I2003._Z._Z._Z._Z._Z._Z.PC` |

#### MIR — Housing Loan Interest Rate Series

All selected lending series refer to bank interest
rates on loans to households for house purchase
(new business), reported at a monthly frequency.

| Country | ECB Series Key |
|---|---|
| Poland | `MIR.M.PL.B.A2C.A.R.A.2250.PLN.N` |
| Austria | `MIR.M.AT.B.A2C.A.R.A.2250.EUR.N` |
| Czechia | `MIR.M.CZ.B.A2C.A.R.A.2250.CZK.N` |
| Slovakia | `MIR.M.SK.B.A2C.A.R.A.2250.EUR.N` |
| Romania | `MIR.M.RO.B.A2C.A.R.A.2250.RON.N` |
| Hungary | `MIR.M.HU.B.A2C.A.R.A.2250.HUF.N` |
| Croatia | `MIR.M.HR.B.A2C.A.R.A.2250.EUR.N` |

#### MIR — Household Deposit Interest Rate Series

All selected deposit series refer to bank interest
rates on deposits from households with agreed maturity,
reported at a monthly frequency.

| Country | Business coverage | Maturity | ECB Series Key |
|---|---|---|---|
| Poland | Outstanding amounts | Up to two years | `MIR.M.PL.B.L22.L.R.A.2250.PLN.O` |
| Austria | New business | Up to one year | `MIR.M.AT.B.L22.F.R.A.2250.EUR.N` |
| Czechia | New business | Up to one year | `MIR.M.CZ.B.L22.F.R.A.2250.CZK.N` |
| Slovakia | New business | Up to one year | `MIR.M.SK.B.L22.F.R.A.2250.EUR.N` |
| Romania | New business | Up to one year | `MIR.M.RO.B.L22.F.R.A.2250.RON.N` |
| Hungary | New business | Up to one year | `MIR.M.HU.B.L22.F.R.A.2250.HUF.N` |
| Croatia | New business | Agreed maturity, unrestricted | `MIR.M.HR.B.L22.A.R.A.2250.EUR.N` |

All statistical series can be retrieved through the
[ECB Data Portal](https://data.ecb.europa.eu/)
using their respective series keys.

#### Methodological Limitations

The selected deposit interest rate series are not
fully homogeneous across all countries.

While five countries are represented by new-business
deposit rates with an agreed maturity of up to one
year, the Polish series refers to outstanding
amounts with an agreed maturity of up to two years,
and the Croatian series covers new business without
the same maturity restriction.

These differences limit the direct comparability
of deposit interest rate levels and may also affect
the timing and magnitude of their responses to
monetary policy changes.

Consequently, deposit interest rates should be
interpreted as indicative rather than strictly
equivalent measures across the selected markets.


#### ECB Data processing

- Selection of relevant country-level time series.
- Filtering observations to the analysed period.
- Standardisation of column names and data structures.
- Integration of 28 country-indicator time series.
- Storage in the MySQL database.
- Extraction of the latest available observations.

**Usage conditions:**

Publicly available ECB statistical data may generally be
reused with appropriate acknowledgement of the source,
subject to the ECB's usage policy and any applicable
third-party rights.

[ECB Statistics Usage Policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html)

All data processing, calculations and visualisations
presented in this project are the author's own work.

### 1.3 Polish Financial Supervision Authority (KNF)

**Dataset:** Monthly banking-sector data
(Miesięczne dane sektora bankowego)

**Source:** [KNF — Monthly Banking-Sector Data](https://www.knf.gov.pl/?articleId=56224&p_id=18)

**Application:**

The source was consulted to examine the structure of
the Polish banking sector and justify the selection
of household housing loans and household deposits
as representative categories for the cross-country
interest rate comparison.

KNF data were used as a methodological reference
rather than as a direct input into the quantitative
analysis or visualisations.

### 1.4 Erste Group

**Document:** Acquisition announcement, 5 May 2025.

**Source:** [Erste Group — Santander Bank Polska Acquisition Announcement](https://www.erstegroup.com/en/news-media/press-releases/2025/05/05/erste-spl)

**Application:**

The announcement was used to identify Erste Group's
stated strategic rationale for entering the Polish
banking market and formulate the analytical question
underlying Part 1.

The corporate statement serves as a reference for
the independent empirical analysis rather than as
an input dataset.

The original publication remains the property of its
respective rights holder.


## Part 2 — Immediate Scale and Group Impact

### 2.1 Erste Group

#### Consolidated Financial Data

**Dataset:** Annual Report 2024 — Key Financials

**Source:** [Erste Group — Annual Report 2024 Downloads](https://www.erstegroup.com/en/investors/annualreport2024/downloads)

**Local file:** `data/erste/erste_key_financials_2024.xlsx`

**Indicators and coverage:**

- Total assets.
- Loans and advances to customers.
- Deposits from customers.
- Total equity.
- Reporting date: 31 December 2024.
- Scope: Consolidated Erste Group.
- Unit: EUR million.

**Application:**

- Assessment of Erste Group's consolidated financial scale.
- Estimation of Santander Bank Polska's contribution
  to the combined financial scale.
- Calculation of the relative shares of the Polish
  operation and the existing Erste Group.

The estimated combined financial scale is based on
the simple addition of reported financial values
rather than formal accounting consolidation.

**Data processing:**

- Extraction of four selected balance-sheet metrics.
- Conversion of formatted values into numeric values.
- Standardisation of metric names and reporting periods.
- Integration into the MySQL database.

#### Local-Market Financial Data

**Dataset:** Key Financials and Operational Data (5 Years)

**Source:** [Erste Group — Annual Report 2024 Downloads](https://www.erstegroup.com/en/investors/annualreport2024/downloads)

**Local file:** `data/erste/erste_key_financials_operational_5_year.xlsx`

**Worksheet:** `AS T08 (CEE local data)`

**Indicators and coverage:**

- Total assets.
- Loans and advances to customers.
- Deposits from customers.
- Total equity.
- Reporting date: 31 December 2024.
- Countries: Austria, Czechia, Slovakia, Romania,
  Hungary, Croatia and Serbia.
- Unit: EUR million.

**Application:**

- Comparison of Santander Bank Polska with Erste Group's
  existing local banking operations.
- Assessment of the relative scale of the Polish business.
- Comparison of the capital base across local markets.

**Data processing:**

- Extraction of country-specific financial data.
- Aggregation of relevant balance-sheet categories.
- Standardisation of metric names and country codes.
- Creation of 28 country-indicator observations.
- Integration into the MySQL database.

#### Usage Conditions

The original financial data and source documents are
published by Erste Group and remain subject to applicable
intellectual property rights.

The project uses selected financial indicators for
independent analytical purposes. Original Excel files
are not redistributed as part of the repository.

Data processing, calculations, visualisations and
analytical interpretations are the author's own work.

[Erste Group — Legal Information](https://www.erstegroup.com/en/legal-information/imprint)

### 2.2 Santander Bank Polska

**Dataset:** Financial Data 2024

**Source:** [Erste Bank Polska — Financial Statements](https://www.erste.pl/relacje-inwestorskie/sprawozdanie-finansowe)

**Local file:** `data/erste_pl/erste_pl_dane_finansowe_2024.xlsx`

**Worksheet:** `BS` (Balance Sheet)

**Indicators and coverage:**

- Total assets.
- Loans and advances to customers.
- Deposits from customers.
- Total equity.
- Reporting date: 31 December 2024.
- Country: Poland.
- Original unit: PLN thousand.
- Analytical unit: EUR million.

The financial data refer to Santander Bank Polska
and are available through the Investor Relations
section of Erste Bank Polska.

**Application:**

- Assessment of Santander Bank Polska's financial scale
  before the transaction.
- Comparison with Erste Group's existing local operations.
- Estimation of the Polish operation's contribution
  to the combined financial scale.

**Data processing:**

- Extraction of four selected balance-sheet metrics.
- Standardisation of metric names.
- Conversion from PLN thousand to EUR million using
  the official NBP exchange rate.
- Rounding converted values to three decimal places.
- Integration into the MySQL database.

**Usage conditions:**

The original financial data and source documents remain
subject to applicable intellectual property rights and
the relevant website terms of use.

The project uses a limited selection of financial
indicators for independent analytical purposes.
The original Excel file is not redistributed.

Data processing, currency conversion, calculations,
visualisations and analytical interpretations are
the author's own work.

[Erste Bank Polska — Website Terms of Use](https://www.erste.pl/przydatne-informacje/regulamin-serwisu)

### 2.3 National Bank of Poland (NBP)

**Dataset:** Table A — Average Exchange Rates

**Source:** [NBP Exchange Rates API](https://api.nbp.pl/)

**Direct observation:** [EUR/PLN — 31 December 2024](https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-12-31/)

**Indicators and coverage:**

- Currency pair: EUR/PLN.
- Exchange rate: 4.2730 PLN per EUR.
- Date: 31 December 2024.
- Rate type: Official daily average exchange rate.

**Application:**

Conversion of Santander Bank Polska's balance-sheet
values into EUR million to enable comparison with
Erste Group's financial data.

**Data processing:**

Values originally reported in PLN thousand are
converted into EUR million using the following formula:

`Value in EUR million = Value in PLN thousand / (1,000 × EUR/PLN rate)`

The resulting values are rounded to three decimal places.

**Usage conditions:**

The exchange rate is obtained from the publicly
accessible official NBP API.

The original exchange rate is attributed to the
National Bank of Poland. Currency conversions and
subsequent calculations are the author's own work.

### 2.4 Erste Group — Acquisition Announcement

**Document:** Acquisition announcement, 5 May 2025.

**Source:** [Erste Group — Santander Bank Polska Acquisition Announcement](https://www.erstegroup.com/en/news-media/press-releases/2025/05/05/erste-spl)

**Application:**

The announcement was used to establish Erste Group's
stated strategic rationale for acquiring Santander
Bank Polska, particularly its objective of achieving
immediate critical mass in the Polish banking market.

The corporate statement provides the strategic
context and analytical hypothesis for Part 2.

The quantitative analysis is conducted independently
using the financial datasets described above.

The original publication remains subject to the
rights of its respective rights holder.


## Part 3 — Santander Geographic Position and Capital Reallocation

### 3.1 Santander Group

**Dataset:** Financial Report 2024 — Country-Level RCB Data

**Source:** [Santander Group — Financial and Economic Information](https://www.santander.com/en/shareholders-and-investors/financial-and-economic-information/quarterly-results)

**Local file:** `data/santander/santander_financial_report_2024.xlsx`

**Worksheet:** `RCB_by_country_EUR`

**Indicators and coverage:**

- Profit before tax.
- Net loans and advances to customers.
- Customer deposits.
- Quarterly period: 2023Q1–2024Q4.
- Annual comparison: 2024 versus 2023.
- Countries: Spain, United Kingdom, Mexico and Brazil.
- Unit: EUR million for absolute financial values
  and percentage for relative changes.

**Application:**

- Comparison of the financial performance and operational
  scale of selected Santander markets.
- Analysis of quarterly financial dynamics.
- Comparison of normalised financial growth.
- Comparison of annual absolute and percentage changes.
- Assessment of Santander's geographical position
  and capital allocation rationale.

**Data processing:**

- Cleaning of original metric labels.
- Extraction of country-specific reporting blocks.
- Extraction of 96 quarterly financial observations.
- Extraction of 24 reported annual change values.
- Standardisation of country codes, metric names
  and reporting periods.
- Transformation from wide to long format.
- Integration into the MySQL database.
- Calculation of normalised financial indices
  using 2023Q1 as the base period (100).

Quarterly financial values and annual absolute and
percentage changes for these four countries are
obtained from Santander Group's reporting.

Normalisation, data processing, visualisations and
analytical interpretations are the author's own work.

**Usage conditions:**

The original financial data and source documents
are published by Santander Group and remain subject
to applicable intellectual property rights and
website terms of use.

The project uses selected financial indicators for
independent analytical purposes. The original Excel
file is not redistributed as part of the repository.

[Santander Group — Legal Notice](https://www.santander.com/en/landing-pages/legal-notice)

### 3.2 Santander Bank Polska

**Dataset:** Financial Data 2024

**Source:** [Erste Bank Polska — Financial Statements](https://www.erste.pl/relacje-inwestorskie/sprawozdanie-finansowe)

**Local file:** `data/erste_pl/erste_pl_dane_finansowe_2024.xlsx`

**Worksheets:**

- `P&L` — Profit and Loss.
- `BS` — Balance Sheet.

**Indicators and coverage:**

- Profit before tax (P&L).
- Loans and advances to customers (BS).
- Deposits from customers (BS).
- Quarterly period: 2023Q1–2024Q4.
- Country: Poland.
- Original unit: PLN thousand.
- Analytical unit: EUR million.

**Application:**

- Assessment of Santander Bank Polska's financial
  performance and operational scale.
- Comparison with selected Santander Group markets.
- Analysis of quarterly financial dynamics.
- Calculation of annual absolute and percentage changes.
- Assessment of Poland's position within Santander
  Group's geographical portfolio.

**Data processing:**

- Extraction of 24 quarterly financial observations
  from two separate financial statement worksheets.
- Standardisation of metric names and reporting periods.
- Combination of profit and loss and balance-sheet data.
- Transformation from wide to long format.
- Conversion from PLN thousand to EUR million using
  official quarter-end NBP exchange rates.
- Independent calculation of annual absolute
  and percentage changes.
- Integration into the MySQL database.
- Calculation of normalised financial indices.

#### Author's Calculations

Unlike the annual changes for Spain, the United Kingdom,
Mexico and Brazil, which are obtained directly from
Santander Group's reporting, Poland's annual changes
are independently calculated by the author.

The calculation methodology distinguishes between
flow and stock variables.

**Profit before tax (flow variable):**

Annual profit before tax is calculated as the sum
of the four quarterly values for each financial year,
following currency conversion.

**Loans and advances to customers and customer
deposits (stock variables):**

Annual changes are calculated by comparing
year-end balance-sheet values (Q4).

For each of the three financial metrics:

`Absolute change = Value 2024 − Value 2023`

`Percentage change = (Value 2024 / Value 2023 − 1) × 100`

This process produces six independently calculated
annual change values for Poland: three absolute
changes and three percentage changes.

#### Normalisation

For all five analysed markets, quarterly financial
values are independently normalised by the author
using the following formula:

`Normalised value = Current value / 2023Q1 value × 100`

The normalisation is implemented in SQL using
the `FIRST_VALUE` window function, partitioned by
country and financial metric.

**Usage conditions:**

The original financial data and source documents
remain subject to applicable intellectual property
rights and relevant website terms of use.

The project uses selected financial indicators for
independent analytical purposes. The original Excel
file is not redistributed.

Data processing, currency conversions, independently
calculated annual changes, normalisation,
visualisations and analytical interpretations
are the author's own work.

[Erste Bank Polska — Website Terms of Use](https://www.erste.pl/przydatne-informacje/regulamin-serwisu)

### 3.3 National Bank of Poland (NBP)

**Dataset:** Table A — Average Exchange Rates

**Source:** [NBP Exchange Rates API](https://api.nbp.pl/)

**Indicators and coverage:**

- Currency pair: EUR/PLN.
- Period: 2023Q1–2024Q4.
- Rate type: Official daily average exchange rate.
- Observation selection: Last published daily
  exchange rate of each quarter.

#### Exchange Rate Observations

| Period | Date | EUR/PLN | Source |
|---|---|---:|---|
| 2023Q1 | 31 March 2023 | 4.6755 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2023-03-31/) |
| 2023Q2 | 30 June 2023 | 4.4503 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2023-06-30/) |
| 2023Q3 | 29 September 2023 | 4.6356 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2023-09-29/) |
| 2023Q4 | 29 December 2023 | 4.3480 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2023-12-29/) |
| 2024Q1 | 29 March 2024 | 4.3009 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-03-29/) |
| 2024Q2 | 28 June 2024 | 4.3130 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-06-28/) |
| 2024Q3 | 30 September 2024 | 4.2791 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-09-30/) |
| 2024Q4 | 31 December 2024 | 4.2730 | [NBP API](https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-12-31/) |

**Application:**

Conversion of Santander Bank Polska's quarterly
financial values into EUR million to enable
comparison with Santander Group's financial data.

**Data processing:**

`Value in EUR million = Value in PLN thousand / (1,000 × EUR/PLN rate)`

The same quarter-end exchange rate convention
is applied to all three Polish financial metrics.

**Usage conditions:**

The exchange rates are obtained from the publicly
accessible official NBP API.

Original exchange rates are attributed to the
National Bank of Poland. Currency conversions
and subsequent calculations are the author's own work.

### 3.4 Santander Group — Corporate Announcements

#### Announcement of the Polish Transaction

**Date:** 5 May 2025.

**Source:** [Santander — Announcement of the Sale of 49% of Santander Bank Polska](https://www.santander.com/en/press-room/press-releases/2025/05/santander-announces-the-sale-of-49-of-santander-polska-to-erste-group-bank-and-agrees-strategic-cooperation-across-cib-and-payments)

**Application:**

Identification of Santander's stated strategic
rationale for the transaction and formulation
of the analytical question underlying Part 3.

#### Acquisition of TSB

**Date:** 1 July 2025.

**Source:** [Santander — Acquisition of TSB from Sabadell](https://www.santander.com/en/press-room/press-releases/2025/07/santander-to-acquire-tsb-from-sabadell-for-2-65-billion)

**Application:**

Examination of Santander's capital allocation
strategy and its decision to strengthen an
existing geographical market through acquisition.

The announced transaction value, expected return
on invested capital and targeted cost synergies
are used as contextual evidence.

#### Completion of the Polish Transaction

**Date:** 9 January 2026.

**Source:** [Santander — Completion of the Sale of 49% of Santander Bank Polska](https://www.santander.com/en/press-room/press-releases/2026/01/santander-completes-the-sale-of-49-of-santander-bank-polska-to-erste-group)

**Application:**

Examination of Santander's stated capital allocation
rationale and the relationship between increased
financial flexibility and the TSB acquisition.

#### Usage Conditions

The corporate announcements provide strategic
context for the independent quantitative analysis.

Statements, transaction details and financial targets
are attributed to Santander Group. Their analytical
interpretation and evaluation are the author's own work.

The original publications remain subject to applicable
intellectual property rights.


## Part 4 — Restructuring Santander's Exposure to the Polish Market

### 4.1 Santander Group — Transaction Completion Announcement

**Document:** Completion of the Sale of 49% of
Santander Bank Polska to Erste Group

**Publication date:** 9 January 2026.

**Source:** [Santander Group — Transaction Completion Announcement](https://www.santander.com/en/press-room/press-releases/2026/01/santander-completes-the-sale-of-49-of-santander-bank-polska-to-erste-group)

**Information used:**

- Cash consideration received from the transaction.
- Net capital gain.
- Impact on Santander Group's CET1 ratio and capital.
- Increased financial flexibility and capital
  allocation opportunities.
- Retained minority stake in Santander Bank Polska
  at the time of completion.
- Acquisition of full ownership of Santander Consumer
  Bank in Poland.
- Strategic cooperation with Erste Group in Corporate
  & Investment Banking (CIB) and potential cooperation
  in payment infrastructure.

**Application:**

- Examination of the financial and strategic outcomes
  of the transaction.
- Assessment of changes in Santander's exposure to
  the Polish banking market.
- Identification of Santander's retained business
  interests and strategic opportunities in Poland.
- Evaluation of the transaction as both capital
  reallocation and business portfolio restructuring.

**Data processing:**

No additional quantitative data processing was
performed in this part.

Selected transaction details and financial outcomes
were obtained from Santander Group's official
announcement and examined in the context of the
empirical findings from the previous parts.

**Usage conditions:**

The original corporate announcement remains subject
to applicable intellectual property rights and
Santander Group's website terms of use.

Reported financial outcomes and transaction details
are attributed to Santander Group. Their strategic
interpretation and evaluation are the author's own work.

The original corporate publication is not redistributed
as part of the repository.

[Santander Group — Legal Notice](https://www.santander.com/en/landing-pages/legal-notice)

### 4.2 Internal Analytical Sources

**Source:** Results of Part 3 — Santander Geographic
Position and Capital Reallocation.

**Application:**

The empirical findings concerning Santander Bank
Polska's profitability, lending growth, deposit growth
and relative operational scale provide the quantitative
context for evaluating Santander's continued presence
in the Polish financial market.

No additional external datasets are introduced.

The interpretation of these findings and their
relationship to Santander's portfolio restructuring
represent the author's independent analytical work.

## Final Project Conclusion

The final conclusion synthesises the empirical
findings, independently calculated indicators and
strategic interpretations developed throughout
Parts 1–4.

No additional external data sources are introduced
in the final conclusion.

All final analytical interpretations and strategic
conclusions are the author's own work.