# Global COVID-19 Health Equity and Recovery Analysis

A descriptive analytics project using **Python, pandas, Matplotlib and Seaborn** to examine reported COVID-19 outcomes, data quality, regional patterns and population-adjusted differences.

> **Disclosure:** This is an independent portfolio analysis of a public dataset. It is not work completed for the United Nations or another public-health organisation, and it does not establish causal relationships.

![Global monthly reported cases](outputs/charts/monthly_cases.png)

## Business question

How did reported COVID-19 cases and deaths differ across countries and continents, how did the pandemic change over time, and what data-quality limitations affect interpretation?

## Data source

- Dataset: Our World in Data Complete COVID-19 Dataset
- Source file expected by the notebook: `data/owid-covid-data.csv`
- Snapshot analysed: 429,435 rows and 67 columns
- Date coverage in the supplied snapshot: through 14 August 2024

The raw and generated cleaned CSV files are excluded because of their size. Run `python download_data.py` to retrieve the source file. The exact source links supplied with the project are preserved in `data/dataset_source_link.txt`.

## Cleaning and validation

- Selected 17 relevant source variables from the original 67 columns.
- Removed 26,525 rows with missing continent values to focus the main analysis on country and territory records rather than aggregate groups.
- Retained 402,910 country-level rows and later generated a 21-column cleaned output after adding time and calculated fields.
- Confirmed zero exact duplicate rows in the cleaned dataset.
- Converted dates and created a monthly reporting field.
- Filled missing daily `new_cases` and `new_deaths` values with zero for the trend analysis while leaving country-profile fields missing.
- Detected 21 infinite case-fatality-rate values caused by zero reported cases in the denominator and replaced those values with missing values.

## Verified findings from the supplied analysis

| Finding | Result |
|---|---:|
| Countries and territories in the latest-record comparison | 243 |
| Continents represented | 6 |
| Highest cumulative reported case total by continent | Asia: 251,147,941 |
| Highest cumulative reported death total by continent | Europe: 1,848,859 |
| Peak global reported monthly cases | January 2022: 94,694,159 |
| Highest reported deaths per million in the latest-country comparison | Peru: 6,601.11 |

These are reported-data summaries from the supplied snapshot. They should not be interpreted as measures of true infections, causal effects or current pandemic conditions.

## Analysis delivered

- Missing-value and merge-quality assessment
- Country-profile and daily-metric tables
- Latest-record country and continent comparisons
- Monthly case and death trend analysis
- Pivot tables and crosstabs
- Six visualisations
- Exported Excel summary tables
- Recommendations and documented limitations

## Repository structure

```text
.
├── data/                  # source link, download guidance and locally generated CSVs
├── notebooks/             # complete executed analysis notebook
├── outputs/charts/        # exported visualisations
├── outputs/               # Excel summary workbook
├── reports/               # report, presentation and reflection
├── download_data.py       # downloads the public source CSV
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
python download_data.py
jupyter notebook
```

Open `notebooks/global_health_equity_analysis.ipynb` and run the cells from the repository root so the relative data and output paths resolve correctly.

## Limitations

- The analysis is descriptive and does not prove causation.
- Reporting practices, testing, definitions and completeness differ across countries and over time.
- Missing contextual variables were not artificially imputed.
- Aggregate rows were removed for the country-level analysis.
- The data snapshot ends in August 2024 and does not represent current conditions.
- Some presentation material uses a scenario-style public-health brief; it should be understood as portfolio communication, not commissioned work.

## Author

**Godwin Charamba**  
MSc Business Analytics  
GitHub: [github.com/godwincharamba](https://github.com/godwincharamba)
