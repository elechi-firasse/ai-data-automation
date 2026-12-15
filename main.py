import pandas as pd
from src import cleaner

df = pd.read_excel("data/raw/Online Retail.xlsx")

df = cleaner.remove_duplicates(df)
df = cleaner.handle_missing_values(df)
df = cleaner.normalize_text(df)


df.to_csv("data/processed/online_retail.csv", index=False)
