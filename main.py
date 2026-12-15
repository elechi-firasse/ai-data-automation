import pandas as pd
from src.cleaner import clean_data

df = pd.read_excel("data/raw/online_retail.xlsx")

cleaned_df = clean_data(df)

print(cleaned_df.head())
print(cleaned_df.shape)

cleaned_df.to_csv(
    "data/processed/cleaned_retail.csv",
    index=False
)
