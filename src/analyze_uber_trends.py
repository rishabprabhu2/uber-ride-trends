"""
Analyze Chicago Uber-style ride trends and generate plots.

Outputs:
- hourly ride demand
- top pickup zones
- trip distance distribution
- fare amount distribution
- summary metrics
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


CLEANED_DATA_PATH = Path("data/processed/chicago_uber_rides_cleaned.csv")
OUTPUT_DIR = Path("outputs/plots")
SUMMARY_PATH = Path("outputs/summary_report.txt")


def save_bar_chart(series: pd.Series, title: str, xlabel: str, ylabel: str, filename: str) -> None:
    plt.figure(figsize=(10, 6))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename)
    plt.close()


def save_histogram(values: pd.Series, title: str, xlabel: str, ylabel: str, filename: str, bins: int = 30) -> None:
    plt.figure(figsize=(10, 6))
    plt.hist(values, bins=bins)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename)
    plt.close()


def estimate_efficiency_opportunity(df: pd.DataFrame) -> float:
    """
    Estimate possible route efficiency improvement.

    This compares average trip duration per mile in the busiest pickup hours
    against the overall average. It is a simple analytics estimate, not a
    production routing model.
    """
    hourly_counts = df.groupby("pickup_hour").size()
    top_hours = hourly_counts.sort_values(ascending=False).head(4).index

    peak_df = df[df["pickup_hour"].isin(top_hours)]
    overall_duration_per_mile = np.mean(df["trip_duration_min"] / df["trip_distance_miles"])
    peak_duration_per_mile = np.mean(peak_df["trip_duration_min"] / peak_df["trip_distance_miles"])

    improvement = ((peak_duration_per_mile - overall_duration_per_mile) / peak_duration_per_mile) * 100
    return round(max(improvement, 0), 2)


def analyze_data(df: pd.DataFrame) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    hourly_demand = df.groupby("pickup_hour").size()
    top_pickup_zones = df["pickup_zone"].value_counts().head(10)

    save_bar_chart(
        hourly_demand,
        "Uber Ride Demand by Hour",
        "Hour of Day",
        "Number of Rides",
        "hourly_ride_demand.png",
    )

    save_bar_chart(
        top_pickup_zones,
        "Top Chicago Pickup Zones",
        "Pickup Zone",
        "Number of Rides",
        "top_pickup_zones.png",
    )

    save_histogram(
        df["trip_distance_miles"],
        "Trip Distance Distribution",
        "Trip Distance (Miles)",
        "Number of Rides",
        "trip_distance_distribution.png",
    )

    save_histogram(
        df["fare_amount"],
        "Fare Amount Distribution",
        "Fare Amount ($)",
        "Number of Rides",
        "fare_distribution.png",
    )

    busiest_hour = int(hourly_demand.idxmax())
    busiest_zone = top_pickup_zones.index[0]
    avg_distance = round(df["trip_distance_miles"].mean(), 2)
    avg_fare = round(df["fare_amount"].mean(), 2)
    efficiency_opportunity = estimate_efficiency_opportunity(df)

    summary = f"""Uber Ride Trends Summary
========================

Total cleaned rides analyzed: {len(df):,}
Busiest pickup hour: {busiest_hour}:00
Most common pickup zone: {busiest_zone}
Average trip distance: {avg_distance} miles
Average fare amount: ${avg_fare}
Estimated route efficiency opportunity: {efficiency_opportunity}%

Key Insight:
Demand is concentrated around commute and evening hours, especially in high-density Chicago zones.
Drivers and dispatch systems could improve efficiency by positioning vehicles near the busiest pickup
zones before peak periods begin.
"""

    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_PATH.write_text(summary)
    print(summary)
    print(f"Saved plots to {OUTPUT_DIR}")
    print(f"Saved summary to {SUMMARY_PATH}")


def main() -> None:
    if not CLEANED_DATA_PATH.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run `python src/clean_data.py` first."
        )

    df = pd.read_csv(CLEANED_DATA_PATH)
    analyze_data(df)


if __name__ == "__main__":
    main()
