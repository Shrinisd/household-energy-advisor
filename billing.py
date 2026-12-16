
# Sample progressive electricity tariff
# Rates are illustrative, not official.

TARIFF_SLABS = [
    {"limit": 100, "rate": 1.50},
    {"limit": 200, "rate": 2.50},
    {"limit": 300, "rate": 4.00},
    {"limit": float("inf"), "rate": 6.00}
]


def calculate_bill(units):
    """
    Calculate electricity bill using progressive slab rates.
    """

    if units < 0:
        raise ValueError("Units cannot be negative.")

    remaining_units = float(units)
    previous_limit = 0
    total_bill = 0

    for slab in TARIFF_SLABS:

        slab_capacity = slab["limit"] - previous_limit

        units_in_slab = min(
            remaining_units,
            slab_capacity
        )

        total_bill += units_in_slab * slab["rate"]

        remaining_units -= units_in_slab
        previous_limit = slab["limit"]

        if remaining_units <= 0:
            break

    return round(total_bill, 2)


def calculate_savings(original_units, reduced_units):

    original_bill = calculate_bill(original_units)
    reduced_bill = calculate_bill(reduced_units)

    savings = original_bill - reduced_bill

    return {
        "original_units": round(original_units, 2),
        "reduced_units": round(reduced_units, 2),
        "original_bill": original_bill,
        "reduced_bill": reduced_bill,
        "estimated_savings": round(savings, 2)
    }


def calculate_what_if(units, reduction_percent):

    if not 0 <= reduction_percent <= 100:
        raise ValueError(
            "Reduction percentage must be between 0 and 100."
        )

    reduced_units = units * (
        1 - reduction_percent / 100
    )

    return calculate_savings(units, reduced_units)
