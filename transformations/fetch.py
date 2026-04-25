import csv
import os

_DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "fetch_transformation_data.csv")


def fetch(datasource: str) -> list[float]:
    with open(_DATA_FILE, newline="") as f:
        for row in csv.reader(f):
            if row[0].strip() == datasource:
                return [float(v) for v in row[1:]]
    raise ValueError(f"Datasource '{datasource}' not found in data file")
