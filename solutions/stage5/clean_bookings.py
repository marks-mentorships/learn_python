import pandas as pd


def clean_bookings(raw):
    """Return a clean copy of the raw bookings."""
    df = raw.drop_duplicates().copy()
    df["status"] = df["status"].str.strip().str.lower()
    df["amount_vnd"] = pd.to_numeric(df["amount_vnd"].str.replace(",", ""))
    df["check_in"] = pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")
    df = df.dropna(subset=["nights", "check_in"])
    df["nights"] = df["nights"].astype("int64")
    return df
