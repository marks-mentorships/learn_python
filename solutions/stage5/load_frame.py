import pandas as pd


def load_bookings(path):
    """Return the bookings as a DataFrame with price_per_night and check_out."""
    df = pd.read_csv(path, parse_dates=["check_in"])
    df["price_per_night"] = df["amount_vnd"] / df["nights"]
    df["check_out"] = df["check_in"] + pd.to_timedelta(df["nights"], unit="D")
    return df
