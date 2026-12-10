import os
from pathlib import Path
import numpy as np
import pandas as pd

from dotenv import load_dotenv
from structures import RegionMapping, MonthsMapping

load_dotenv()
FILE_PATH = os.getenv('FILE_PATH')
SAVE_PATH = Path(os.getenv('DATA_PATH')) / 'interim'
SAVE_PATH.mkdir(parents=True, exist_ok=True)

sheets = pd.read_excel(FILE_PATH, sheet_name=None, header=6)

for name, df in sheets.items():
    if len(name) < 4:
        print(f"Processing sheet: {name}")
        df = df.rename(columns={df.columns[0]: 'Регион'})
        df.columns = [MonthsMapping().short_month(c) for c in df.columns]
        df = df.dropna(subset=['Регион'])
        df['Регион'] = df['Регион'].apply(RegionMapping().normalize_regions)
        df = df.dropna(subset=['Регион'])
        df = df.groupby('Регион', sort=False).first()
        df.columns = pd.DatetimeIndex([MonthsMapping().to_date(c) for c in df.columns])
        df.to_csv(SAVE_PATH / f"{name.lower()}.csv", index=True, header=True, encoding='utf-8')
