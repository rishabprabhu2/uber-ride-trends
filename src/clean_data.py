"""
Clean Chicago Uber-style ride data.

Cleaning steps:
1. Parse timestamps.
2. Remove invalid timestamp rows.
3. Remove invalid Chicago latitude and longitude values.
4. Remove impossible trip distances, durations, and fares.
5. Add useful time-based columns.
"""

from pathlib import Path
import pandas as pd


RAW_DATA_PATH = Path("data/raw/chicago_uber_rides.csv")
CLEANED_DATA_PATH = Path("data/processed/chicago_uber_rides_cleaned.csv")


def is_valid_chicago_coordinate(df: pd.DataFrame) -> pd.Series:
    chicago_lat_range = df["pickup_lat"].between(41.60, 42.10) & df["dropoff_lat"].between(41.60, 42.10)
    chicago_lon_range = df["pickup_lon"].between(-88.00, -87.40) & df["dropoff_lon"].between(-88.00, -87.40)
    return chicago_lat_range & chicago_lon_range


def clean_uber_data(df: pd.DataFrame) -> pd.DataFrame:
    original_rows = len(df)

    df = df.copy()
    df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"], errors="coerce")

    invalid_timestamp_count = df["pickup_datetime"].isna().sum()
    df = df.dropna(subset=["pickup_datetime"])

    valid_coordinates = is_valid_chicago_coordinate(df)
    invalid_gps_count = (~valid_coordinates).sum()
    df = df[valid_coordinates]

    valid_trip_values = (
        df["trip_distance_miles"].between(0.1, 60)
        & df["trip_duration_min"].between(1, 180)
        & df["fare_amount"].between(3, 200)
    )
    invalid_trip_count = (~valid_trip_values).sum()
    df = df[valid_trip_values]

    df["pickup_hour"] = df["pickup_datetime"].dt.hour
    df["pickup_day"] = df["pickup_datetime"].dt.day_name()
    df["is_weekend"] = df["pickup_day"].isin(["Saturday", "Sunday"])
    df["fare_per_mile"] = df["fare_amount"] / df["trip_distance_miles"]

    df = df.sort_values("pickup_datetime").reset_index(drop=True)

    print("Cleaning Summary")
    print("----------------")
    print(f"Original rows: {original_rows:,}")
    print(f"Invalid timestamps removed: {invalid_timestamp_count:,}")
    print(f"Invalid GPS rows removed: {invalid_gps_count:,}")
    print(f"Invalid trip rows removed: {invalid_trip_count:,}")
    print(f"Final cleaned rows: {len(df):,}")

    return df


def main() -> None:
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(
            "Raw dataset not found. Run `python src/generate_sample_data.py` first."
        )

    df = pd.read_csv(RAW_DATA_PATH)
    cleaned_df = clean_uber_data(df)

    CLEANED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"\nSaved cleaned dataset to {CLEANED_DATA_PATH}")


if __name__ == "__main__":
    main()
