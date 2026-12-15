import pandas as pd
from src.cleaner import remove_duplicates, handle_missing_values

df = pd.read_excel("data/raw/Online Retail.xlsx")

df = remove_duplicates(df)
df = handle_missing_values(df)


df.to_csv("data/processed/online_retail.csv", index=False)