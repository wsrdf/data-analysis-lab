import pandas as pd
import numpy as np


SAVE_PATH = '/Users/wsrdf/Documents/data-analysis-lab/Data'

REMOVE_REGIONS = [
    "Краснодарский край (с учетом ФТ «Сириус»)",
    "Российская Федерация без учета новых субъектов (с 01.01.2023)",
    "Архангельская область",
    "Тюменская область",
    "Российская Федерация",
    "Астраханская область",
    "ГУ МВД России по г.Санкт-Петербургу и Ленинградской области",
    "Архангельская область (с а/о )",
    "Тюменская область (с а/о)",
]

sheets = pd.read_excel('raw_x.xlsx', sheet_name=None, header=6, index_col=0) # make raw_data with Y in it

def check_shape(df: pd.DataFrame, name: str = 'df'):
    print(f"Df {name} - Shape: {df.shape}")

def get_regions(df):
    print(df.index.values)

def check_numeric_or_not(df: pd.DataFrame):
    # отбор числовых колонок
    df_numeric = df.select_dtypes(include=[np.number])
    numeric_cols = df_numeric.columns.values
    print(numeric_cols)

    # отбор нечисловых колонок
    df_non_numeric = df.select_dtypes(exclude=[np.number])
    non_numeric_cols = df_non_numeric.columns.values
    print(non_numeric_cols)

for name, df in sheets.items():
    
    if "x1" in name.lower() and len(name) < 4:
        # print(f"Processing sheet: {name}")

        # clear unwanted regions
        df = df.drop(index=REMOVE_REGIONS, errors="ignore")
        df = df[~df.index.astype(str).str.contains('федеральный округ', case=False, na=False)]
        df = df.sort_index()
        
        # check df
        get_regions(df)
        # check_shape(df, name)
    
        # df.to_csv(f"{SAVE_PATH}/{name}.csv", index=True, header=True, encoding='utf-8')

