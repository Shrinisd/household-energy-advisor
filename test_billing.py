
from billing import (
    calculate_bill,
    calculate_savings,
    calculate_what_if
)

# Test different slab boundaries
test_units = [0, 50, 100, 150, 200, 250, 300, 400]

print("========== BILL CALCULATIONS ==========")

for units in test_units:
    bill = calculate_bill(units)

    print(
        f"Units: {units:>5} kWh | "
        f"Bill: Rs. {bill:>8.2f}"
    )

# What-if example
print("\n========== WHAT-IF ANALYSIS ==========")

result = calculate_what_if(250, 20)

for key, value in result.items():
    print(f"{key}: {value}")

print("\nBilling tests completed!")
