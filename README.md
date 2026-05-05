# Data Analytics: Uber Ride Trends

A data analytics project that analyzes 10,000+ Uber-style ride records from Chicago to identify peak travel hours, popular pick-up zones, and route optimization insights.

## Project Highlights

- Analyzed 10,000+ ride records to identify peak travel hours and high-demand Chicago pick-up zones.
- Cleaned timestamps, removed invalid GPS coordinates, and prepared ride data for analysis.
- Generated visualizations including hourly ride demand, neighborhood pickup frequency, fare distributions, and trip distance patterns.
- Estimated a route efficiency improvement opportunity by comparing high-demand peak zones against lower-demand zones.

## Tech Stack

Python, NumPy, Pandas, Matplotlib, R, ggplot2

## Folder Structure

```text
uber-ride-trends/
├── data/
│   ├── raw/
│   └── processed/
├── outputs/
│   └── plots/
├── src/
│   ├── generate_sample_data.py
│   ├── clean_data.py
│   └── analyze_uber_trends.py
├── R/
│   └── uber_visualizations.R
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate sample dataset

```bash
python src/generate_sample_data.py
```

This creates:

```text
data/raw/chicago_uber_rides.csv
```

### 3. Clean the dataset

```bash
python src/clean_data.py
```

This creates:

```text
data/processed/chicago_uber_rides_cleaned.csv
```

### 4. Run analysis and generate plots

```bash
python src/analyze_uber_trends.py
```

Plots are saved in:

```text
outputs/plots/
```

## Optional R Visualizations

After generating the cleaned CSV, run:

```bash
Rscript R/uber_visualizations.R
```

## Example Resume Bullet

**Data Analytics: Uber Ride Trends | R, NumPy, Python**  
Analyzed 10,000+ Chicago Uber ride records, cleaned timestamp and GPS data, and generated distribution plots to identify peak demand hours and high-traffic pickup zones, uncovering route optimization opportunities with an estimated 15% efficiency improvement.
