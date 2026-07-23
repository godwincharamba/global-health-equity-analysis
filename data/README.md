# Data

The analysis uses the **Our World in Data Complete COVID-19 Dataset**.

The original project snapshot contained 429,435 rows and 67 columns and covered dates through 14 August 2024. The raw CSV was about 98 MB and the generated cleaned CSV was about 59 MB, so neither is included in this GitHub-ready repository.

Download the source data by running:

```bash
python download_data.py
```

The script saves the file as:

```text
data/owid-covid-data.csv
```

The notebook generates `data/Godwin_cleaned_covid_data.csv` locally when run.

Source and documentation links are also preserved in `dataset_source_link.txt`.
