
import unittest
from io import StringIO

import pandas as pd

from analysis import (
    load_data,
    calculate_summary,
    calculate_daily_usage,
    calculate_weekly_usage,
    calculate_monthly_usage,
    find_peak_days,
)

from billing import calculate_bill, calculate_what_if


class TestHouseholdEnergyAdvisor(unittest.TestCase):

    def setUp(self):
        self.valid_csv = StringIO(
            "date,house_id,kwh_used,ac_hours,occupants,avg_temp_c\n"
            "2026-01-01,H1,10,5,3,30\n"
            "2026-01-02,H1,20,6,3,31\n"
            "2026-02-01,H1,15,4,3,29\n"
        )

    def test_01_valid_dataset_loads(self):
        df = load_data(self.valid_csv)
        self.assertEqual(len(df), 3)

    def test_02_missing_column_is_rejected(self):
        csv_data = StringIO(
            "date,house_id,kwh_used\n"
            "2026-01-01,H1,10\n"
        )
        with self.assertRaises(ValueError):
            load_data(csv_data)

    def test_03_empty_dataset_is_rejected(self):
        with self.assertRaises(Exception):
            load_data(StringIO(""))

    def test_04_invalid_date_is_rejected(self):
        csv_data = StringIO(
            "date,house_id,kwh_used,ac_hours,occupants,avg_temp_c\n"
            "invalid-date,H1,10,5,3,30\n"
        )
        with self.assertRaises(ValueError):
            load_data(csv_data)

    def test_05_negative_usage_is_rejected(self):
        csv_data = StringIO(
            "date,house_id,kwh_used,ac_hours,occupants,avg_temp_c\n"
            "2026-01-01,H1,-10,5,3,30\n"
        )
        with self.assertRaises(ValueError):
            load_data(csv_data)

    def test_06_ac_hours_above_24_is_rejected(self):
        csv_data = StringIO(
            "date,house_id,kwh_used,ac_hours,occupants,avg_temp_c\n"
            "2026-01-01,H1,10,25,3,30\n"
        )
        with self.assertRaises(ValueError):
            load_data(csv_data)

    def test_07_summary_calculations(self):
        df = load_data(self.valid_csv)
        summary = calculate_summary(df)

        self.assertEqual(summary["total_usage"], 45)
        self.assertEqual(summary["average_daily_usage"], 15)
        self.assertEqual(summary["maximum_daily_usage"], 20)
        self.assertEqual(summary["minimum_daily_usage"], 10)

    def test_08_daily_usage_calculation(self):
        df = load_data(self.valid_csv)
        daily = calculate_daily_usage(df)

        self.assertEqual(len(daily), 3)
        self.assertEqual(daily["kwh_used"].sum(), 45)

    def test_09_weekly_usage_calculation(self):
        df = load_data(self.valid_csv)
        weekly = calculate_weekly_usage(df)

        self.assertGreater(len(weekly), 0)
        self.assertAlmostEqual(weekly["kwh_used"].sum(), 45)

    def test_10_monthly_usage_calculation(self):
        df = load_data(self.valid_csv)
        monthly = calculate_monthly_usage(df)

        self.assertEqual(len(monthly), 2)
        self.assertAlmostEqual(monthly["kwh_used"].sum(), 45)

    def test_11_peak_days_detection(self):
        df = load_data(self.valid_csv)
        peaks = find_peak_days(df)

        self.assertEqual(len(peaks), 3)
        self.assertEqual(peaks.iloc[0]["kwh_used"], 20)

    def test_12_bill_calculation(self):
        self.assertEqual(calculate_bill(100), 150.00)
        self.assertEqual(calculate_bill(150), 275.00)

    def test_13_zero_usage_bill(self):
        self.assertEqual(calculate_bill(0), 0.00)

    def test_14_what_if_savings_calculation(self):
        result = calculate_what_if(100, 10)

        self.assertEqual(result["original_units"], 100)
        self.assertEqual(result["reduced_units"], 90)
        self.assertEqual(result["original_bill"], 150.00)
        self.assertEqual(result["reduced_bill"], 135.00)
        self.assertEqual(result["estimated_savings"], 15.00)


if __name__ == "__main__":
    unittest.main(verbosity=2)
