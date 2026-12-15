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

def validate_transactions(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    before = len(df)

    # Keep positive quantities
    df = df[df["Quantity"] > 0]

    # Keep positive prices
    df = df[df["UnitPrice"] > 0]

    # Exclude cancelled transactions
    df = df[
        ~df["InvoiceNo"].astype("string")
        .str.startswith("C", na=False)
    ]

    # Remove rows with missing essential information
    df = df.dropna(
        subset=["InvoiceNo", "CustomerID", "InvoiceDate"]
    )

    after = len(df)

    print(f"Excluded {before - after} transactions")
    print(f"Remaining valid sales transactions: {after}")

    return df

def add_calculated_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Calculate total transaction value
    df["TotalPrice"] = (
        df["Quantity"] * df["UnitPrice"]
    ).round(2)

    # Convert InvoiceDate to datetime
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Extract date information
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month
    df["Day"] = df["InvoiceDate"].dt.day
    df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
    df["Hour"] = df["InvoiceDate"].dt.hour

    # Identify weekend transactions
    df["IsWeekend"] = df["InvoiceDate"].dt.dayofweek >= 5

    print("Calculated columns added successfully")

    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = remove_duplicates(df)
    df = handle_missing_values(df)
    df = normalize_text(df)
    df = validate_transactions(df)
    df = add_calculated_columns(df)

    return df
