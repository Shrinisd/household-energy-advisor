
import pandas as pd
import random
from datetime import date, timedelta

# Reproducible synthetic dataset
random.seed(42)

rows = []
start_date = date.today() - timedelta(days=119)

for i in range(120):
    current_date = start_date + timedelta(days=i)

    # Simulated outdoor temperature
    temperature = round(random.uniform(24, 39), 1)

    # Number of occupants
    occupants = random.choices(
        [1, 2, 3, 4, 5],
        weights=[5, 15, 35, 30, 15]
    )[0]

    # AC usage increases on hotter days
    ac_hours = round(
        random.uniform(0, 4) +
        max(0, temperature - 27) * 0.55,
        1
    )
    ac_hours = min(ac_hours, 12)

    # Calculate realistic daily electricity consumption
    kwh_used = (
        2.5
        + ac_hours * 0.85
        + occupants * 0.65
        + max(0, temperature - 25) * 0.12
        + random.uniform(-0.8, 1.2)
    )

    kwh_used = max(0, round(kwh_used, 2))

    rows.append({
        "date": current_date,
        "house_id": "H001",
        "kwh_used": kwh_used,
        "ac_hours": ac_hours,
        "occupants": occupants,
        "avg_temp_c": temperature
    })

# Create DataFrame
df = pd.DataFrame(rows)

# Save CSV
df.to_csv("data/energy_usage.csv", index=False)

print("Dataset generated successfully!")
print(f"Total records: {len(df)}")
print("\nFirst 5 records:")
print(df.head())
print("\nDataset information:")
print(df.describe())
