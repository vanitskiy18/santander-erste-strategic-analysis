# Project Setup and Reproduction Guide

This document describes how to configure the environment,
obtain the required datasets, initialise the MySQL database,
run the analytical notebooks and reproduce the
Santander–Erste Strategic Analysis project.

The pre-generated HTML report is available at
[`docs/index.html`](../docs/index.html) and can be opened
directly in a web browser without installing Python or MySQL.

The following instructions are intended for users who
wish to reproduce the analysis independently.

## 1. Prerequisites

The following software is required:

- Python 3.14 (the development environment used for this project).
- MySQL Server 8.0 or later.
- MySQL Workbench or another compatible SQL client.
- Git.
- A Python development environment with Jupyter notebook support.

The project was developed using PyCharm on Windows 11.

MySQL Server must be installed and running locally
before executing the data processing scripts.

## 2. Clone the Repository

Clone the repository using Git:

```bash
git clone https://github.com/vanitskiy18/santander-erste-strategic-analysis.git
cd santander-erste-strategic-analysis
```

Access to the repository is required if it is private.

All subsequent terminal commands should be executed
from the project root directory unless stated otherwise.

## 3. Python Environment

### 3.1 Create a Virtual Environment

```bash
python -m venv .venv
```

### 3.2 Activate the Virtual Environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):

```cmd
.venv\Scripts\activate.bat
```

macOS and Linux:

```bash
source .venv/bin/activate
```

### 3.3 Install Dependencies

```bash
python -m pip install -r setup/requirements.txt
```

The required Python packages and their versions are
specified in [requirements.txt](requirements.txt).

The project's main dependencies include:

| Package | Purpose |
|---|---|
| pandas | Data processing and SQL query execution |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| openpyxl | Reading Excel workbooks |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL database driver |
| python-dotenv | Loading environment variables |
| ipykernel | Jupyter notebook execution |
| nbformat | Reading and combining notebooks |
| nbconvert | HTML report generation |

The dependency file specifies the versions of the main
packages used in the original development environment.
Additional dependencies are installed automatically
by pip.

## 4. Data Acquisition

Original datasets are not included in the repository.

Users must obtain the required datasets independently
from their official sources, subject to the respective
providers' terms of use.

Detailed dataset descriptions, source links, statistical
series identifiers, reporting periods and usage
conditions are provided in [DATA_SOURCES.md](../DATA_SOURCES.md).

### 4.1 Required Directory Structure

Create the following directory structure within
the project root:

```text
data/
├── ecb/
├── eurostat/
├── erste/
├── erste_pl/
└── santander/
```

The original filenames used by the data providers
may differ from the local filenames expected by
the Python scripts.

Rename downloaded files according to the following
instructions.

### 4.2 Eurostat

Download the GDP and main components dataset
(`nama_10_gdp`) in TSV format.

Save the file as:

```text
data/eurostat/eurostat_gdp.tsv
```

The dataset must include annual real GDP growth
observations for the following countries:

- Poland (PL)
- Austria (AT)
- Czechia (CZ)
- Slovakia (SK)
- Romania (RO)
- Hungary (HU)
- Croatia (HR)

Required period: 2019–2024.

Required dataset dimensions:

- Unit: `CLV_PCH_PRE`.
- National accounts indicator: `B1GQ`.
- Frequency: annual.

The original Eurostat dimension structure and
year columns must be preserved.

The Python script automatically filters the required
indicator, countries and years.

### 4.3 European Central Bank (ECB)

Download the 28 statistical series specified in
Section 1.2 of [DATA_SOURCES.md](../DATA_SOURCES.md)
from the ECB Data Portal.

Each series must be downloaded separately in CSV format.

The CSV files must preserve the following structure:

- `DATE`
- `TIME PERIOD`
- A single column containing the selected indicator values.

The files must be named as follows:

| Country | Loans | Deposits | ROA | ROE |
|---|---|---|---|---|
| Poland | `ecb_loans_pl.csv` | `ecb_deposits_pl.csv` | `ecb_roa_pl.csv` | `ecb_roe_pl.csv` |
| Austria | `ecb_loans_at.csv` | `ecb_deposits_at.csv` | `ecb_roa_at.csv` | `ecb_roe_at.csv` |
| Czechia | `ecb_loans_cz.csv` | `ecb_deposits_cz.csv` | `ecb_roa_cz.csv` | `ecb_roe_cz.csv` |
| Slovakia | `ecb_loans_sk.csv` | `ecb_deposits_sk.csv` | `ecb_roa_sk.csv` | `ecb_roe_sk.csv` |
| Romania | `ecb_loans_ro.csv` | `ecb_deposits_ro.csv` | `ecb_roa_ro.csv` | `ecb_roe_ro.csv` |
| Hungary | `ecb_loans_hu.csv` | `ecb_deposits_hu.csv` | `ecb_roa_hu.csv` | `ecb_roe_hu.csv` |
| Croatia | `ecb_loans_hr.csv` | `ecb_deposits_hr.csv` | `ecb_roa_hr.csv` | `ecb_roe_hr.csv` |

Save all 28 CSV files in:

```text
data/ecb/
```

Required period: 2019–2024.

The Python script automatically identifies the metric
and country code from each filename.

Do not include additional files matching the same
filename patterns, as they may be processed
unintentionally.

### 4.4 Erste Group

Download the following datasets from the
Erste Group Annual Report 2024 download page:

- Key Financials 2024.
- Key Financials and Operational Data (5 Years).

Save the files as:

```text
data/erste/erste_key_financials_2024.xlsx
data/erste/erste_key_financials_operational_5_year.xlsx
```

The operational dataset must contain the worksheet:

`AS T08 (CEE local data)`

The original worksheet structure, row order and
column positions must be preserved.

### 4.5 Santander Bank Polska

Download the historical Financial Data 2024 workbook
from the Investor Relations section of Erste Bank Polska.

Save the file as:

```text
data/erste_pl/erste_pl_dane_finansowe_2024.xlsx
```

The workbook must contain the following worksheets:

- `BS` — Balance Sheet.
- `P&L` — Profit and Loss.

The original worksheet structure must be preserved.

This workbook is used in both Part 2 and Part 3.

### 4.6 Santander Group

Download the Financial Report 2024 workbook from
Santander Group's Financial and Economic Information
section.

Save the file as:

```text
data/santander/santander_financial_report_2024.xlsx
```

The workbook must contain the worksheet:

`RCB_by_country_EUR`

The original worksheet structure, country reporting
blocks and column positions must be preserved.

### 4.7 National Bank of Poland (NBP)

The eight official EUR/PLN exchange rate observations
used in the project are defined directly in the Python
data processing scripts.

No additional file download is required.

The original observations, dates and official API
links are documented in [DATA_SOURCES.md](../DATA_SOURCES.md).

### 4.8 Additional References

KNF banking-sector statistics and corporate
announcements are used as methodological and
strategic references.

These materials are not required as local input
files for executing the data processing scripts.

### 4.9 Data Version Considerations

The processing scripts were developed using specific
historical dataset versions and their original
file structures.

Subsequent revisions of statistical observations,
changes to Excel worksheet layouts or changes to
download formats may affect reproducibility.

If an updated dataset differs from the original
structure, the corresponding preprocessing script
may require adaptation.

## 5. Database Configuration

The project uses a local MySQL database named:

```text
santander_erste_analysis
```

The connection is managed through:

[`configuration/database.py`](../configuration/database.py)

The default connection settings are:

| Parameter | Value |
|---|---|
| Database system | MySQL |
| Driver | PyMySQL |
| Host | localhost |
| Port | 3306 |
| Username | root |
| Database | santander_erste_analysis |
| Password | Loaded from `.env` |

### 5.1 Configure Environment Variables

Create a `.env` file in the project root using
the provided [.env.example](.env.example) template.

Windows (PowerShell):

```powershell
Copy-Item setup/.env.example .env
```

Windows (Command Prompt):

```cmd
copy setup\.env.example .env
```

macOS and Linux:

```bash
cp setup/.env.example .env
```

Open `.env` and replace the placeholder with your
local MySQL password:

```dotenv
MYSQL_PASSWORD=your_mysql_password
```

If necessary, quote the password according to
python-dotenv syntax.

The resulting directory structure should be:

```text
santander-erste-strategic-analysis/
├── configuration/
│   └── database.py
├── setup/
│   ├── .env.example
│   ├── requirements.txt
│   └── SETUP.md
└── .env
```

The actual `.env` file must remain in the project root,
not inside the `setup/` directory.

It must remain local and must not be committed
to version control.

### 5.2 Alternative MySQL Configuration

The username, host, port and database name are
defined in `configuration/database.py`.

If your MySQL installation uses a different
configuration, adjust the corresponding parameters
in that file.

A dedicated MySQL user with the required database
permissions may be used instead of the default
root account.

## 6. Database Initialisation

Open MySQL Workbench and connect to your local
MySQL Server.

Execute the following SQL scripts in order:

1. [create_part1_tables.sql](../sql_data_processing/create_part1_tables.sql)
2. [create_part2_tables.sql](../sql_data_processing/create_part2_tables.sql)
3. [create_part3_tables.sql](../sql_data_processing/create_part3_tables.sql)

The first script creates the
`santander_erste_analysis` database if it does
not already exist.

The remaining scripts use the same database
and create their respective tables.

### Database Tables

| Table | Analytical part | Purpose |
|---|---|---|
| `gdp` | Part 1 | Annual real GDP growth |
| `ecb` | Part 1 | Banking and interest rate statistics |
| `local_markets_2024` | Part 2 | Local banking market comparison |
| `erste_2024` | Part 2 | Consolidated Erste Group financial data |
| `santander_dynamic` | Part 3 | Quarterly financial dynamics |
| `santander_changes` | Part 3 | Annual absolute and percentage changes |

The database tables include primary keys and unique
constraints to maintain data integrity.

The table creation scripts are intended for the
initial setup of an empty project database.
They do not automatically replace existing tables.

### 6.1 Verify the Connection

After creating the database, run the following
command from the project root:

```bash
python -c "from configuration.database import engine; conn = engine.connect(); print('Connection successful'); conn.close()"
```

If the connection is successful, the project
is ready for data processing.

## 7. Data Processing

Ensure that:

- The virtual environment is activated.
- All required datasets are correctly named and placed.
- MySQL Server is running.
- The database schema has been created.
- The `.env` file contains the correct password.

Execute the three Python modules from the
project root in the following order.

### 7.1 Part 1

```bash
python -m python_data_processing.prepare_part_1_data
```

Processes Eurostat and ECB datasets, standardises
their structures and loads the results into
the `gdp` and `ecb` tables.

Source code:
[prepare_part_1_data.py](../python_data_processing/prepare_part_1_data.py)

### 7.2 Part 2

```bash
python -m python_data_processing.prepare_part_2_data
```

Processes consolidated Erste Group data, local-market
financial data and Santander Bank Polska balance-sheet
data, including currency conversion.

The results are stored in `local_markets_2024`
and `erste_2024`.

Source code:
[prepare_part_2_data.py](../python_data_processing/prepare_part_2_data.py)

### 7.3 Part 3

```bash
python -m python_data_processing.prepare_part_3_data
```

Processes Santander Group country-level financial
data and Santander Bank Polska quarterly financial
statements.

The script also performs currency conversions and
independently calculates annual absolute and
percentage changes for Poland.

The results are stored in `santander_dynamic`
and `santander_changes`.

Source code:
[prepare_part_3_data.py](../python_data_processing/prepare_part_3_data.py)

Part 4 does not require a separate data processing
script or database table.

### 7.4 Verify the Imported Data

Execute the following queries in MySQL Workbench:

```sql
USE santander_erste_analysis;

SELECT COUNT(*) FROM gdp;
SELECT COUNT(*) FROM ecb;
SELECT COUNT(*) FROM local_markets_2024;
SELECT COUNT(*) FROM erste_2024;
SELECT COUNT(*) FROM santander_dynamic;
SELECT COUNT(*) FROM santander_changes;
```

Expected row counts for the corporate financial
datasets are:

| Table | Expected rows |
|---|---:|
| `local_markets_2024` | 32 |
| `erste_2024` | 4 |
| `santander_dynamic` | 120 |
| `santander_changes` | 15 |

Eurostat and ECB row counts depend on the available
observations in the downloaded statistical series.

### 7.5 Reprocessing Existing Data

The Python scripts use append-based database loading.

Running a script again without clearing its
corresponding tables may result in duplicate-key
errors because of the unique constraints.

If a dataset needs to be reprocessed, back up any
data that must be retained and clear only the
corresponding project tables before rerunning
the relevant script.

The tables associated with each processing script are:

| Processing script | Corresponding tables |
|---|---|
| `prepare_part_1_data.py` | `gdp`, `ecb` |
| `prepare_part_2_data.py` | `local_markets_2024`, `erste_2024` |
| `prepare_part_3_data.py` | `santander_dynamic`, `santander_changes` |

For example, to reprocess Part 2:

```sql
USE santander_erste_analysis;

TRUNCATE TABLE local_markets_2024;
TRUNCATE TABLE erste_2024;
```

Then rerun:

```bash
python -m python_data_processing.prepare_part_2_data
```

**Warning:** TRUNCATE permanently removes all rows
from the specified tables. Only use this operation
on the intended project tables after backing up
any data that must be retained.

## 8. Running the SQL Analysis

The SQL queries used throughout the research
are available in:

- [part1_analysis.sql](../sql_analysis/part1_analysis.sql)
- [part2_analysis.sql](../sql_analysis/part2_analysis.sql)
- [part3_analysis.sql](../sql_analysis/part3_analysis.sql)

These scripts can be opened and executed
independently in MySQL Workbench.

They provide access to the underlying analytical
queries and intermediate results.

Running these scripts separately is not required
before executing the Jupyter notebooks, as the
relevant queries are also included in the notebooks.

## 9. Running the Analytical Notebooks

The four analytical notebooks are located in:

[`analysis/`](../analysis/)

Open the project in PyCharm or another
Jupyter-compatible development environment.

Select the Python interpreter associated
with the project's `.venv` virtual environment.

Ensure that the project root is available on
the Python import path so the notebooks can
import `configuration.database`.

If necessary, add the project root to the
PYTHONPATH environment variable before launching
the notebook environment.

Windows (PowerShell):

```powershell
$env:PYTHONPATH = (Get-Location).Path
```

Windows (Command Prompt):

```cmd
set PYTHONPATH=%CD%
```

macOS and Linux:

```bash
export PYTHONPATH="$PWD"
```

Execute the notebooks in the following order:

1. `part1_introduction_&_market_attractiveness.ipynb`
2. `part2_immediate_scale_&_group_impact.ipynb`
3. `part3_santander_geographic_position_&_capital_reallocation.ipynb`
4. `part4_restructuring_santander's_exposure_to_polish_market_&_final_strategic_conclusion.ipynb`

Restart the notebook kernel and execute all cells
in each quantitative notebook.

Save the notebooks after execution to preserve
the generated outputs and visualisations.

Part 4 contains the strategic interpretation
and final project conclusion and does not
require database execution.

## 10. HTML Report Generation

The project includes an automated HTML report
generation script:

[`build_html.py`](../build_html.py)

After executing and saving the analytical notebooks,
run the following command from the project root:

```bash
python build_html.py
```

### 10.1 Report Generation Process

The script:

1. Locates all `part*.ipynb` files in the
   `analysis/` directory.
2. Sorts the notebooks by filename to preserve
   the analytical sequence.
3. Combines their cells into a single notebook.
4. Converts the combined notebook into HTML
   using nbconvert and the JupyterLab template.
5. Adds an interactive Table of Contents based
   on the document's headings.
6. Adds responsive styling and automatic
   code wrapping to improve readability.
7. Sets the report title.
8. Creates the output directory if necessary
   and saves the final HTML document.

The generated report is saved as:

```text
docs/index.html
```

### 10.2 Viewing the Report

Open `docs/index.html` in a web browser.

The report contains the analytical narrative,
Python code, SQL queries included in the notebooks,
saved outputs, visualisations and strategic conclusions.

The interactive Table of Contents enables
navigation between the analytical sections.

The generated report is responsive and includes
styling for printing.

### 10.3 Important Considerations

The HTML generation script uses the saved notebook
outputs and does not independently execute
the quantitative analysis.

Therefore:

- MySQL does not need to be running if the
  notebook outputs have already been generated.
- Original datasets are not required to regenerate
  the HTML from saved notebooks.
- Changes to the analytical notebooks require
  regeneration of the HTML report.
- Changes to the quantitative analysis require
  execution and saving of the affected notebooks
  before regenerating the report.

The original notebook filenames should be preserved
to maintain the intended analytical sequence.

Viewing the existing HTML report does not require
a Python environment or database connection.

## 11. Troubleshooting

| Problem | Possible solution |
|---|---|
| ModuleNotFoundError | Verify the selected Python interpreter, installed dependencies and project import path. |
| MySQL connection refused | Verify that MySQL Server is running and the connection settings are correct. |
| Access denied | Verify the MySQL username, password and permissions. |
| Unknown database | Execute the database initialisation scripts. |
| Table does not exist | Execute the corresponding SQL table creation script. |
| Table already exists | The schema may already have been initialised. Verify the existing tables before proceeding. |
| FileNotFoundError | Verify dataset filenames, directory structure and working directory. |
| Worksheet not found | Verify that the correct historical Excel workbook was downloaded. |
| Duplicate entry | Back up and clear the corresponding tables before reprocessing. |
| Missing HTML visualisations | Execute and save all quantitative notebooks before generating the report. |
| Unexpected financial values | Verify dataset versions, original worksheet structures and statistical series identifiers. |
| Incorrect HTML section order | Verify the notebook filenames and their numbering. |
| Outdated HTML report | Save the modified notebooks and rerun `build_html.py`. |

## 12. Data Usage and Attribution

Original third-party datasets are not redistributed
as part of the repository.

Users are responsible for obtaining the required
source materials independently and complying with
the applicable conditions of use.

Detailed data attribution, methodological
descriptions and links to the original sources
are provided in [DATA_SOURCES.md](../DATA_SOURCES.md).

The availability of this project's source code
does not grant additional rights to third-party
financial data or source documents.
