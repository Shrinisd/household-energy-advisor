
import pandas as pd


REQUIRED_COLUMNS = [
    "date",
    "house_id",
    "kwh_used",
    "ac_hours",
    "occupants",
    "avg_temp_c"
]


def load_data(file):
    """Load and validate electricity consumption data."""

    df = pd.read_csv(file)

    # Check required columns
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    if df.empty:
        raise ValueError("The uploaded CSV is empty.")

    # Convert and validate data types
    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    numeric_columns = [
        "kwh_used",
        "ac_hours",
        "occupants",
        "avg_temp_c"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError(
            "Dataset contains missing or invalid values."
        )

    if (df["kwh_used"] < 0).any():
        raise ValueError("Electricity usage cannot be negative.")

    if (df["ac_hours"] < 0).any() or (df["ac_hours"] > 24).any():
        raise ValueError("AC hours must be between 0 and 24.")

    df = df.sort_values("date").reset_index(drop=True)

    return df


def calculate_summary(df):

    summary = {
        "total_usage": round(df["kwh_used"].sum(), 2),
        "average_daily_usage": round(
            df["kwh_used"].mean(), 2
        ),
        "maximum_daily_usage": round(
            df["kwh_used"].max(), 2
        ),
        "minimum_daily_usage": round(
            df["kwh_used"].min(), 2
        ),
        "average_ac_hours": round(
            df["ac_hours"].mean(), 2
        ),
        "average_temperature": round(
            df["avg_temp_c"].mean(), 2
        )
    }

    return summary


def calculate_daily_usage(df):

    return (
        df.groupby("date")["kwh_used"]
        .sum()
        .reset_index()
    )


def calculate_weekly_usage(df):

    return (
        df.set_index("date")["kwh_used"]
        .resample("W")
        .sum()
        .reset_index()
    )


def calculate_monthly_usage(df):

    return (
        df.set_index("date")["kwh_used"]
        .resample("ME")
        .sum()
        .reset_index()
    )


def find_peak_days(df):

    peak_days = df.nlargest(
        5, "kwh_used"
    )[["date", "kwh_used", "ac_hours", "avg_temp_c"]]

    return peak_days
