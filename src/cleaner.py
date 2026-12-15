import pandas as pd

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(f"Removed {before - after} duplicate rows")

    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    print("Missing values before cleaning:")
    print(df.isnull().sum())

    before = len(df)

    df = df.dropna(subset=["CustomerID"])

    df["Description"] = df["Description"].fillna("Unknown")

    print(f"Removed {before - len(df)} rows")

    print("Missing values after cleaning:")
    print(df.isnull().sum())

    return df

def normalize_text(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    columns = ["Description", "Country"]

    for column in columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
            .str.lower()
        )

    print("Text normalization completed")

    return df