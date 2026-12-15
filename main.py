import pandas as pd


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates()
    print(f"Removed {before - len(df)} duplicate rows")
    return df


df = pd.read_excel("data/raw/Online Retail.xlsx")

df = remove_duplicates(df)

df.to_csv("data/processed/online_retail.csv", index=False)