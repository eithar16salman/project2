import pandas as pd


def inspect_data(df):
    """Display basic information about the dataset before cleaning."""

    print("")
    print("DATA INSPECTION")
    print("-" * 40)

    print("Shape:", df.shape)

    print("")
    print("Column data types:")
    print(df.dtypes)

    print("")
    print("Missing values per column:")
    print(df.isnull().sum())

    print("")
    print("Duplicate rows:", df.duplicated().sum())


def clean_data(df):
    """Clean and prepare the dataset for analysis."""

    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert date column
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )

    # Convert numerical columns
    df["Sales"] = pd.to_numeric(
        df["Sales"],
        errors="coerce"
    )

    df["Profit"] = pd.to_numeric(
        df["Profit"],
        errors="coerce"
    )

    df["Discount"] = pd.to_numeric(
        df["Discount"],
        errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"],
        errors="coerce"
    )

    # Handle missing categorical values
    df["Customer Name"] = df["Customer Name"].fillna(
        "Unknown Customer"
    )

    df["Region"] = df["Region"].fillna(
        "Unknown Region"
    )

    df["State"] = df["State"].fillna(
        "Unknown State"
    )

    # Handle missing numerical values
    df["Discount"] = df["Discount"].fillna(0)
    df["Quantity"] = df["Quantity"].fillna(1)

    # Remove rows where essential analysis fields are invalid
    df = df.dropna(
        subset=[
            "Order Date",
            "Sales",
            "Profit"
        ]
    )

    return df


def validate_cleaned_data(df):
    """Validate the dataset after cleaning."""

    print("")
    print("CLEANED DATA VALIDATION")
    print("-" * 40)

    print("Data types:")
    print(df.dtypes)

    print("")
    print("Missing values:")
    print(df.isnull().sum())

    print("")
    print("Duplicate rows:", df.duplicated().sum())

    print("")
    print("Descriptive statistics:")
    print(df.describe())

