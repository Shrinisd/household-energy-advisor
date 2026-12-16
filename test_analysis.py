
from analysis import (
    load_data,
    calculate_summary,
    calculate_daily_usage,
    calculate_weekly_usage,
    calculate_monthly_usage,
    find_peak_days
)

# Load generated dataset
df = load_data("data/energy_usage.csv")

print("\n========== DATASET ==========")
print(df.head())

print("\n========== SUMMARY ==========")
summary = calculate_summary(df)

for key, value in summary.items():
    print(f"{key}: {value}")

print("\n========== DAILY USAGE ==========")
print(calculate_daily_usage(df).head())

print("\n========== WEEKLY USAGE ==========")
print(calculate_weekly_usage(df).head())

print("\n========== MONTHLY USAGE ==========")
print(calculate_monthly_usage(df))

print("\n========== TOP 5 PEAK DAYS ==========")
print(find_peak_days(df))

print("\nAnalysis completed successfully!")
