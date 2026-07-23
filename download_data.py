from pathlib import Path
from urllib.request import urlretrieve

URL = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
TARGET = Path(__file__).resolve().parent / "data" / "owid-covid-data.csv"

TARGET.parent.mkdir(parents=True, exist_ok=True)
if TARGET.exists():
    print(f"Dataset already exists: {TARGET}")
else:
    print("Downloading the Our World in Data COVID-19 dataset...")
    urlretrieve(URL, TARGET)
    print(f"Saved to: {TARGET}")
