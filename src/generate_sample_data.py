"""
Generate a synthetic Chicago Uber-style ride dataset.

This file creates 10,500 ride records with some intentionally messy data:
- invalid timestamps
- invalid GPS coordinates
- missing values
- outlier fares and distances

The cleaning script will remove or fix these records.
"""

from pathlib import Path
import numpy as np
import pandas as pd


RAW_DATA_PATH = Path("data/raw/chicago_uber_rides.csv")


def generate_sample_data(num_records: int = 10500, seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)

    chicago_zones = [
        ("Loop", 41.8781, -87.6298),
        ("River North", 41.8925, -87.6341),
        ("West Loop", 41.8848, -87.6476),
        ("Lincoln Park", 41.9214, -87.6513),
        ("Wicker Park", 41.9088, -87.6796),
        ("Hyde Park", 41.7943, -87.5907),
        ("Logan Square", 41.9231, -87.7093),
        ("Lakeview", 41.9398, -87.6589),
        ("O'Hare", 41.9742, -87.9073),
        ("South Loop", 41.8567, -87.6248),
    ]

    zone_names = [zone[0] for zone in chicago_zones]
    zone_weights = np.array([0.18, 0.14, 0.12, 0.10, 0.08, 0.06, 0.07, 0.09, 0.10, 0.06])
    zone_weights = zone_weights / zone_weights.sum()

    pickup_indices = np.random.choice(len(chicago_zones), size=num_records, p=zone_weights)
    dropoff_indices = np.random.choice(len(chicago_zones), size=num_records)

    start_date = pd.Timestamp("2025-04-01")
    random_days = np.random.randint(0, 30, size=num_records)

    # More rides during commute and evening hours
    hours = np.random.choice(
        range(24),
        size=num_records,
        p=np.array([
            0.015, 0.010, 0.008, 0.006, 0.006, 0.015,
            0.045, 0.075, 0.080, 0.055, 0.040, 0.040,
            0.045, 0.045, 0.040, 0.045, 0.055, 0.080,
            0.085, 0.070, 0.055, 0.040, 0.025, 0.020
        ]) / 1.0
    )

    minutes = np.random.randint(0, 60, size=num_records)
    timestamps = [
        start_date + pd.Timedelta(days=int(day), hours=int(hour), minutes=int(minute))
        for day, hour, minute in zip(random_days, hours, minutes)
    ]

    pickup_zone = []
    dropoff_zone = []
    pickup_lat = []
    pickup_lon = []
    dropoff_lat = []
    dropoff_lon = []

    for p_idx, d_idx in zip(pickup_indices, dropoff_indices):
        p_name, p_lat, p_lon = chicago_zones[p_idx]
        d_name, d_lat, d_lon = chicago_zones[d_idx]

        pickup_zone.append(p_name)
        dropoff_zone.append(d_name)
        pickup_lat.append(p_lat + np.random.normal(0, 0.01))
        pickup_lon.append(p_lon + np.random.normal(0, 0.01))
        dropoff_lat.append(d_lat + np.random.normal(0, 0.01))
        dropoff_lon.append(d_lon + np.random.normal(0, 0.01))

    trip_distance_miles = np.clip(np.random.gamma(shape=2.2, scale=2.4, size=num_records), 0.3, 30)
    trip_duration_min = np.clip(trip_distance_miles * np.random.normal(4.2, 0.8, size=num_records), 3, 120)
    fare_amount = 3.25 + trip_distance_miles * 2.15 + trip_duration_min * 0.35 + np.random.normal(0, 2.0, size=num_records)
    fare_amount = np.clip(fare_amount, 4.50, 120)

    df = pd.DataFrame({
        "ride_id": [f"ride_{i + 1:05d}" for i in range(num_records)],
        "pickup_datetime": timestamps,
        "pickup_zone": pickup_zone,
        "dropoff_zone": dropoff_zone,
        "pickup_lat": pickup_lat,
        "pickup_lon": pickup_lon,
        "dropoff_lat": dropoff_lat,
        "dropoff_lon": dropoff_lon,
        "trip_distance_miles": np.round(trip_distance_miles, 2),
        "trip_duration_min": np.round(trip_duration_min, 1),
        "fare_amount": np.round(fare_amount, 2),
    })

    # Add roughly 400 messy timestamp rows
    bad_timestamp_indices = np.random.choice(df.index, size=420, replace=False)
    df.loc[bad_timestamp_indices[:200], "pickup_datetime"] = "not_a_timestamp"
    df.loc[bad_timestamp_indices[200:], "pickup_datetime"] = ""

    # Add invalid Chicago GPS coordinates
    bad_gps_indices = np.random.choice(df.index, size=180, replace=False)
    df.loc[bad_gps_indices[:90], "pickup_lat"] = 0
    df.loc[bad_gps_indices[:90], "pickup_lon"] = 0
    df.loc[bad_gps_indices[90:], "dropoff_lat"] = 95
    df.loc[bad_gps_indices[90:], "dropoff_lon"] = -200

    return df


def main() -> None:
    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df = generate_sample_data()
    df.to_csv(RAW_DATA_PATH, index=False)
    print(f"Generated sample dataset with {len(df):,} rows at {RAW_DATA_PATH}")


if __name__ == "__main__":
    main()
