
import pandas as pd

from analysis import (
    calculate_summary,
    calculate_daily_usage,
    find_peak_days
)

from ai_advisor import analyze_energy_usage


def main():

    try:
        # Load dataset
        df = pd.read_csv("data/energy_usage.csv")

        # Perform energy analysis
        summary = calculate_summary(df)
        daily_usage = calculate_daily_usage(df)
        peak_usage = find_peak_days(df)

        # Generate AI recommendations
        result = analyze_energy_usage(
            summary,
            daily_usage,
            peak_usage
        )

        print("\n===== AI ENERGY ADVISOR =====\n")
        print(result)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
