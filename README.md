
# Santander–Erste Strategic Analysis

![Python](https://img.shields.io/badge/Python-3.14-blue)
![pandas](https://img.shields.io/badge/pandas-Data%20Analysis-blue)
![MySQL](https://img.shields.io/badge/MySQL-Relational%20Database-00758F)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-Database%20Integration-red)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualisation-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
[![Live Report](https://img.shields.io/badge/Live_Report-GitHub_Pages-238636)](https://vanitskiy18.github.io/santander-erste-strategic-analysis/)

An independent financial and strategic analysis of
Erste Group's acquisition of a controlling stake in Santander Bank Polska,
examining the transaction from the perspectives of
both banking institutions.

The project combines macroeconomic statistics, banking-sector
indicators and corporate financial data to investigate market
attractiveness, operational scale, geographical positioning
and capital allocation strategies.

The analysis is supported by a relational MySQL database,
Python-based data processing, SQL queries, financial
calculations and original data visualisations.

---

## Explore the Analysis

The project can be explored from both analytical and
technical perspectives.

### Analytical Report

- **[Full Interactive Report](https://vanitskiy18.github.io/santander-erste-strategic-analysis/)** — the complete
  analysis, including financial visualisations, Python code,
  SQL queries and strategic conclusions. The report features
  an interactive table of contents for convenient navigation.

- **[Jupyter Notebooks](analysis/)** — four original
  analytical notebooks containing the research methodology,
  code, outputs and interpretation of the results.

### Technical Implementation

- **[Python Data Processing](python_data_processing/)** —
  extraction, cleaning, transformation and integration
  of heterogeneous financial datasets.
- **[SQL Database Schema](sql_data_processing/)** —
  relational database structure and data integrity constraints.
- **[SQL Analysis](sql_analysis/)** —
  analytical queries, financial calculations and
  comparative analysis.
- **[Data Source Documentation](DATA_SOURCES.md)** —
  detailed documentation of the original datasets,
  methodological decisions and data usage conditions.
- **[Project Setup Guide](setup/SETUP.md)** —
  instructions for independently reproducing the analysis.

The existing HTML report can be viewed without installing
Python, configuring MySQL or downloading the original datasets.

---

## Business Context & Project Objective

The sale of a controlling stake in Santander Bank Polska
to Erste Group provides an interesting example of how
the same banking asset can have different strategic
value for two multinational financial institutions.

For Erste Group, the transaction represented an opportunity
to enter one of Central and Eastern Europe's largest
economies through the acquisition of an established,
profitable and financially significant banking institution.
Rather than developing its presence in Poland organically,
Erste could immediately establish a substantial market
position and expand its geographical portfolio within
a relatively familiar economic and banking environment.

For Santander Group, the transaction represented a strategic
capital allocation decision rather than a simple withdrawal
from an underperforming market. Despite the strong financial
performance of its Polish subsidiary, the divestment created
additional financial flexibility and opportunities to
allocate capital towards other strategic markets and
business priorities, while maintaining a selected presence
in the Polish financial sector.

The central question of this project is therefore:

> How can the same banking asset be strategically
> attractive to the acquiring institution while
> simultaneously representing a rational divestment
> opportunity for the selling group?

Rather than relying solely on corporate statements,
the project transforms the strategic rationale
communicated by both institutions into measurable
analytical questions and evaluates them using
economic and financial data.

The project was developed as an independent portfolio
case study to demonstrate the ability to connect
technical data analysis with financial reasoning
and real-world business strategy.

---

## Key Business Questions

The analysis is structured around four main
strategic questions:

1. **Market attractiveness and compatibility**

   To what extent did Poland combine attractive
   economic performance with banking-sector
   characteristics comparable to those of
   Erste Group's existing markets?

2. **Immediate operational scale**

   How significant was Santander Bank Polska
   relative to Erste Group's existing local
   operations and consolidated financial scale?

3. **Geographical positioning and capital reallocation**

   Does Santander's geographical structure and
   financial performance across its major markets
   support the strategic rationale for reallocating capital?

4. **Restructuring market exposure**

   How did Santander's exposure to the Polish
   banking market change following the transaction?

---

## Tools & Technical Implementation

### Core Technologies

| Technology | Application |
|---|---|
| Python | Data processing and analytical workflows |
| pandas | Data extraction, cleaning, transformation and integration |
| MySQL | Relational storage of financial and economic data |
| SQL | Data retrieval, aggregation and analytical calculations |
| SQLAlchemy | Integration between Python and MySQL |
| Matplotlib | Comparative financial visualisations |
| Jupyter Notebook | Analytical reporting and interpretation |
| nbconvert | Automated HTML report generation |
| python-dotenv | Environment-based database configuration |

### Python & Data Processing

The project integrates several independent data sources
with different file formats, reporting structures,
measurement units and observation frequencies.

The implemented techniques include:

- Extraction of financial data from multi-sheet Excel workbooks.
- Processing of CSV and TSV statistical datasets.
- Automated identification and extraction of
  country-specific reporting blocks.
- String manipulation and regular expressions.
- Boolean filtering and conditional transformations.
- DataFrame concatenation and restructuring.
- Transformation from wide to long format.
- Standardisation of metric names and country identifiers.
- Aggregation of financial reporting categories.
- Currency conversion using official exchange rates.
- Independent calculation of absolute and percentage changes.
- Integration of processed datasets into MySQL.

A particularly comprehensive example is the
[Part 3 data processing script](python_data_processing/prepare_part_3_data.py),
which integrates differently structured financial statements,
performs quarterly currency conversions and independently
calculates annual financial changes for Santander Bank Polska.

### SQL & Relational Database

The project uses a dedicated MySQL database consisting
of six tables, organised according to the analytical
requirements of the research.

The SQL implementation includes:

- Relational database design.
- Primary keys and composite unique constraints.
- Data retrieval and conditional filtering.
- Common Table Expressions (CTEs).
- JOIN operations.
- Grouping and aggregation.
- Calculation of relative financial shares.
- Window functions.
- Time-series normalisation using `FIRST_VALUE`.

Selected SQL implementations:

- [Part 1 — Macroeconomic and Banking Indicators](sql_analysis/part1_analysis.sql)
- [Part 2 — Financial Scale and Group Impact](sql_analysis/part2_analysis.sql)
- [Part 3 — Financial Dynamics and Capital Reallocation](sql_analysis/part3_analysis.sql)

### Financial & Economic Analysis

The analytical methodology combines:

- Comparative macroeconomic analysis.
- Banking-sector profitability analysis.
- Household lending and deposit interest rate comparisons.
- Balance-sheet analysis.
- Profitability and operational scale comparisons.
- Absolute and relative financial changes.
- Differentiation between stock and flow variables.
- Indexed financial time series.
- Geographical portfolio analysis.
- Strategic interpretation of capital allocation decisions.

### Data Pipeline

<p align="center">
  <img src="images/data_pipeline.jpg" alt="Data Processing and Analytical Pipeline" width="450">
</p>

The project separates data preparation, relational
storage, analytical queries and reporting into distinct
components, supporting a structured and reproducible
analytical workflow.

---

## Analysis Scope & Methodology

The research consists of four complementary parts,
each examining a specific aspect of the transaction.

| Part | Analytical focus | Period |
|---|---|---|
| Part 1 | Market attractiveness and compatibility | 2019–2024 |
| Part 2 | Immediate operational scale and group impact | 2024Q4 |
| Part 3 | Geographical positioning and capital reallocation | 2023Q1–2024Q4 |
| Part 4 | Restructuring Santander's market exposure | Transaction outcomes, January 2026 |

### Part 1 — Market Attractiveness and Compatibility

Comparison of Poland with six of Erste Group's
existing geographical markets using five
macroeconomic and banking-sector indicators:

- Real GDP growth.
- Return on Assets (ROA).
- Return on Equity (ROE).
- Household housing loan interest rates.
- Household deposit interest rates.

The analysis combines historical dynamics with
comparisons of average, median and latest
available observations, depending on the indicator.

Its purpose is to assess both Poland's economic
attractiveness and the compatibility of its banking
environment with Erste Group's existing markets.

### Part 2 — Immediate Scale and Group Impact

Comparison of Santander Bank Polska with
seven existing Erste Group local banking operations
and the group's consolidated financial position.

The analysis focuses on four financial indicators:

- Total assets.
- Loans and advances to customers.
- Deposits from customers.
- Total equity.

The relative contribution of Santander Bank Polska
to the estimated combined financial scale is
calculated for each indicator.

The comparison is based on the simple addition of
reported financial values rather than formal
accounting consolidation.

### Part 3 — Santander Geographic Position and Capital Reallocation

Comparison of Santander Bank Polska with selected
Santander Group operations in Spain, the United Kingdom,
Mexico and Brazil.

Three financial indicators are examined:

- Profit before tax.
- Net loans and advances to customers.
- Customer deposits.

The comparison uses three analytical perspectives:

- Absolute quarterly financial values.
- Normalised financial dynamics (2023Q1 = 100).
- Annual absolute and percentage changes.

Poland's annual financial changes are independently
calculated from quarterly financial statements,
distinguishing between profit before tax as a flow
variable and balance-sheet indicators as stock variables.

### Part 4 — Restructuring Santander's Exposure to the Polish Market

Examination of the reported financial and strategic
outcomes of the transaction, including released capital,
retained ownership interests and continued participation
in selected segments of the Polish financial market.

The analysis combines Santander's official transaction
announcement with the empirical findings obtained
in the preceding sections.

---

## Key Findings

### 1. Poland Combined Strong Economic Performance with a Relatively Familiar Banking Environment

Poland demonstrated relatively strong economic
performance across the analysed markets over 2019–2024.

It achieved the **second-highest average GDP growth**
and the **highest median GDP growth** among the
seven economies included in the comparison.

Although Polish banking-sector profitability and
interest rate indicators did not consistently
rank among the strongest markets, their historical
dynamics were broadly comparable with those
observed across Erste Group's existing markets.

These findings support the interpretation of Poland
as an attractive expansion opportunity offering
both growth potential and a relatively familiar
economic and banking environment.

![Average and Median Real GDP Growth](images/avg_%26_median_gdp_growth.png)

*Source: Eurostat — GDP and main components (nama_10_gdp).
Author's calculations and visualisation.*

### 2. Santander Bank Polska Offered Erste Immediate Critical Mass

Santander Bank Polska was already comparable
in financial scale to Erste Group's largest
existing local banking operations.

Its acquisition therefore represented not only
entry into a new geographical market, but also
a substantial increase in the group's overall
financial scale.

Based on the selected financial indicators as
of 31 December 2024, the Polish operation would
represent the following estimated shares of
the combined financial scale:

| Financial indicator | Estimated Polish share |
|---|---:|
| Total assets | 16.8% |
| Loans and advances to customers | 15.8% |
| Deposits from customers | 18.3% |
| Total equity | 20.8% |

The particularly substantial contribution to
total equity highlights the financial significance
of the acquired operation relative to Erste's
existing geographical portfolio.

![Santander Bank Polska Share of Combined Financial Scale](images/santander_pl_scale.png)

*Source: Erste Group — Key Financials 2024;
Santander Bank Polska — Financial Data 2024;
NBP exchange rate. Author's calculations and visualisation.
Estimated combined values are based on simple addition
rather than formal accounting consolidation.*

### 3. Santander's Decision Was Not Driven Simply by Weak Polish Financial Performance

Despite its relatively smaller operational scale
compared with Santander's largest geographical
markets, Santander Bank Polska demonstrated
competitive financial performance.

Among the five analysed markets, the Polish
operation recorded the strongest percentage growth
in lending and deposit volumes between 2023 and 2024.

It also achieved the largest absolute increase
in lending volumes within the comparison group.

These findings indicate that Santander Bank Polska
was an attractive and growing banking asset rather
than an obviously underperforming operation.

![Santander Geographic Market Changes, 2024 vs 2023](images/santander_changes.png)

*Source: Santander Group — Financial Report 2024;
Santander Bank Polska — Financial Data 2024;
NBP exchange rates. Annual changes for Poland independently
calculated by the author; author's visualisation.*

Nevertheless, Santander's larger existing markets
could offer additional opportunities for economies
of scale, operational integration and strategic
synergies.

The announced acquisition of TSB in the United
Kingdom provides an example of this strategic
direction.

The findings therefore provide partial support
for Santander's capital reallocation rationale,
while not establishing whether the reallocation
will ultimately generate superior financial returns.

### 4. Santander Restructured Rather than Entirely Abandoned Its Presence in Poland

According to Santander's official transaction
completion announcement, the transaction generated:

- Approximately **€7 billion** in cash consideration
  from the sale of stakes in Santander Bank Polska
  and the Polish asset management business.
- Approximately **€1.9 billion** in net capital gain.
- An increase in the CET1 ratio of approximately
  **95 basis points**.

At the same time, Santander retained a minority
stake of 9.7% in Santander Bank Polska at the time
of completion, acquired full ownership of Santander
Consumer Bank in Poland and established strategic
cooperation with Erste Group in Corporate &
Investment Banking.

The transaction therefore changed both the scale
and the nature of Santander's participation in
the Polish financial market.

*Source: [Santander Group — Transaction Completion Announcement, 9 January 2026](https://www.santander.com/en/press-room/press-releases/2026/01/santander-completes-the-sale-of-49-of-santander-bank-polska-to-erste-group).*

---

## Final Strategic Conclusion

The findings support the interpretation that
the Santander–Erste transaction was consistent
with the different strategic positions of the
two banking groups.

**From Erste Group's perspective**, Santander Bank
Polska represented a substantial expansion
opportunity in an economically attractive and
geographically compatible market, providing
immediate operational scale.

**From Santander Group's perspective**, the same
asset represented a valuable and growing, but
relatively smaller operation whose divestment
could create financial flexibility and support
alternative strategic opportunities.

The transaction also enabled Santander to
restructure its Polish business portfolio
without entirely withdrawing from the market.

The central conclusion of the project is that
the strategic value of an asset depends not
only on its individual financial performance,
but also on its relative position within
a company's geographical structure, business
portfolio and capital allocation strategy.

Consequently, the acquisition and divestment
of the same asset can represent two economically
rational strategic decisions rather than
contradictory assessments of its value.

The analysis supports the strategic rationale
communicated by both institutions, but does not
establish whether their decisions will ultimately
generate superior financial returns.

---

## Data Sources & Methodological Considerations

The project combines public institutional statistics
with selected corporate financial information.

| Source | Application |
|---|---|
| Eurostat | Real GDP growth |
| European Central Bank (ECB) | Banking profitability and interest rates |
| Polish Financial Supervision Authority (KNF) | Banking-sector structure and methodological context |
| Erste Group | Consolidated and local-market financial data |
| Santander Group | Country-level financial data and corporate announcements |
| Santander Bank Polska | Historical quarterly financial statements |
| National Bank of Poland (NBP) | Official EUR/PLN exchange rates |

Detailed documentation is available in
[DATA_SOURCES.md](DATA_SOURCES.md), including:

- Original source links and dataset descriptions.
- Exact identifiers of all 28 ECB statistical series.
- Financial reporting periods and measurement units.
- Original Excel worksheet names.
- Currency conversion methodology.
- Independently calculated financial indicators.
- Methodological limitations.
- Third-party data usage conditions.

### Methodological Considerations

Several considerations should be taken into account
when interpreting the empirical findings:

- Selected household deposit interest rate series
  differ in maturity and business coverage.
- Corporate reporting scopes may differ between
  Santander Group's country-level RCB data and
  Santander Bank Polska's financial statements.
- Estimated combined financial values do not
  represent formal accounting consolidation.
- Currency conversion uses a consistent quarter-end
  exchange rate convention, including for quarterly
  profit before tax.
- Historical financial performance does not
  establish the future effectiveness of either
  institution's capital allocation strategy.

The analysis is intended as an evidence-based
evaluation of strategic rationale rather than
a forecast of future financial performance.

---

## Project Structure

```text
santander-erste-strategic-analysis/
│
├── analysis/
│   ├── part1_introduction_&_market_attractiveness.ipynb
│   ├── part2_immediate_scale_&_group_impact.ipynb
│   ├── part3_santander_geographic_position_&_capital_reallocation.ipynb
│   └── part4_restructuring_santander's_exposure_to_polish_market_&_final_strategic_conclusion.ipynb
│
├── configuration/
│   └── database.py
│
├── docs/
│   └── index.html
│
├── images/
│   ├── avg_&_median_gdp_growth.png
│   ├── data_pipeline.jpg
│   ├── santander_changes.png
│   └── santander_pl_scale.png
│
├── python_data_processing/
│   ├── prepare_part_1_data.py
│   ├── prepare_part_2_data.py
│   └── prepare_part_3_data.py
│
├── setup/
│   ├── .env.example
│   ├── requirements.txt
│   └── SETUP.md
│
├── sql_analysis/
│   ├── part1_analysis.sql
│   ├── part2_analysis.sql
│   └── part3_analysis.sql
│
├── sql_data_processing/
│   ├── create_part1_tables.sql
│   ├── create_part2_tables.sql
│   └── create_part3_tables.sql
│
├── build_html.py
├── DATA_SOURCES.md
├── .gitignore
└── README.md
```

Original datasets, local database credentials
and the Python virtual environment are not
included in the repository.

---

## Reproducing the Analysis

A complete guide to reproducing the project
is available in [SETUP.md](setup/SETUP.md).

The guide covers:

- Python environment configuration.
- Dependency installation.
- Original dataset acquisition.
- MySQL database configuration and initialisation.
- Data processing.
- SQL analysis.
- Jupyter notebook execution.
- HTML report generation.
- Troubleshooting.

Python dependencies are specified in
[requirements.txt](setup/requirements.txt).

A database configuration template is provided in
[.env.example](setup/.env.example).

Users wishing only to explore the analytical
results can open the pre-generated
[HTML report](https://vanitskiy18.github.io/santander-erste-strategic-analysis/) without
reproducing the underlying database or
data processing workflow.

---

## Use of AI Tools

Generative AI tools were used selectively to improve workflow efficiency and support specific aspects of project development.

**AI tools and models:**

- OpenAI ChatGPT — GPT-5.6 Sol and GPT-6.2 (Medium reasoning effort).
- Miro AI — workflow diagram generation for the README.

**Areas of application:**

- **Report automation:** generation of `build_html.py`, including custom HTML, CSS and JavaScript for automated report generation and interactive navigation.
- **Technical documentation:** generation of `SETUP.md` to provide a structured and comprehensive guide to reproducing the project.
- **Financial and economic terminology:** clarification of English-language financial terminology and the appropriate wording of analytical findings, particularly where I was
  already familiar with the underlying concepts in Polish
  or Russian.

The use of AI allowed me to focus primarily on data processing, SQL implementation, financial analysis and strategic interpretation while optimising supporting technical and documentation tasks.

---

## Author

**Arseniy Vanitskiy**

University of Warsaw  
Faculty of Economic Sciences

---

## License & Third-Party Data

This project was developed for non-commercial
educational and professional portfolio purposes.

Original third-party datasets, corporate financial
reports and source documents are not redistributed
as part of the repository.

All third-party materials remain subject to
their respective rights and conditions of use.

The project distinguishes between original
financial data, independently calculated indicators,
data processing, visualisations and analytical
interpretations.

Detailed source attribution and relevant usage
conditions are available in
[DATA_SOURCES.md](DATA_SOURCES.md).

No additional rights to third-party data or
materials are granted through this repository.
