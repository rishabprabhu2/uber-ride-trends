# Optional R visualizations for the Uber Ride Trends project

library(ggplot2)

data_path <- "data/processed/chicago_uber_rides_cleaned.csv"
output_dir <- "outputs/plots"

if (!file.exists(data_path)) {
  stop("Cleaned CSV not found. Run python src/clean_data.py first.")
}

if (!dir.exists(output_dir)) {
  dir.create(output_dir, recursive = TRUE)
}

rides <- read.csv(data_path)

hourly_plot <- ggplot(rides, aes(x = pickup_hour)) +
  geom_bar() +
  labs(
    title = "Uber Ride Demand by Hour",
    x = "Hour of Day",
    y = "Number of Rides"
  )

ggsave(
  filename = file.path(output_dir, "r_hourly_ride_demand.png"),
  plot = hourly_plot,
  width = 10,
  height = 6
)

distance_plot <- ggplot(rides, aes(x = trip_distance_miles)) +
  geom_histogram(bins = 30) +
  labs(
    title = "Trip Distance Distribution",
    x = "Trip Distance in Miles",
    y = "Number of Rides"
  )

ggsave(
  filename = file.path(output_dir, "r_trip_distance_distribution.png"),
  plot = distance_plot,
  width = 10,
  height = 6
)

print("R visualizations saved successfully.")
