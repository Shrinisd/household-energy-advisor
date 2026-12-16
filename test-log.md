# Household Energy Advisor — Test Log

**Test Date:** 16 December 2026  
**Environment:** Python 3.11  
**Testing Framework:** Python unittest  
**Total Automated Tests:** 14  
**Passed:** 14  
**Failed:** 0  
**Overall Result:** PASS

## 1. Test Results

| Test No. | Test Case | Expected Result | Status |
|---|---|---|---|
| 1 | Load valid CSV dataset | Dataset loads successfully | PASS |
| 2 | Dataset with missing columns | Validation error | PASS |
| 3 | Empty dataset | Dataset rejected | PASS |
| 4 | Invalid date values | Validation error | PASS |
| 5 | Negative electricity usage | Validation error | PASS |
| 6 | AC hours above 24 | Validation error | PASS |
| 7 | Summary calculations | Correct totals, average, minimum and maximum | PASS |
| 8 | Daily usage calculation | Correct daily consumption | PASS |
| 9 | Weekly usage calculation | Correct weekly consumption | PASS |
| 10 | Monthly usage calculation | Correct monthly consumption | PASS |
| 11 | Peak-day detection | Highest usage days identified | PASS |
| 12 | Electricity bill calculation | Correct slab-based bill | PASS |
| 13 | Zero electricity usage | Bill equals zero | PASS |
| 14 | What-if savings calculation | Correct reduced usage and estimated savings | PASS |

## 2. Test Execution

Command executed:

```bash
python -m unittest test_project.py
```

Output:

```text
..............
----------------------------------------------------------------------
Ran 14 tests in 0.025s

OK
```

## 3. Testing Summary

All 14 automated unit tests passed successfully.

The tests verified:
- Dataset loading and validation.
- Electricity consumption calculations.
- Daily, weekly and monthly aggregation.
- Peak usage identification.
- Progressive electricity tariff calculations.
- Zero-usage handling.
- Electricity savings simulation.

## 4. Limitations

- These results cover automated unit tests, not complete end-to-end testing.
- Streamlit interface interactions and CSV uploads should also be manually checked.
- Groq AI recommendations require separate API integration testing.
- Electricity tariff rates are illustrative and not official utility tariffs.

## 5. Conclusion

The tested data-processing and billing functions behaved as expected for all 14 automated test cases. Further manual testing and deployment verification will be performed before final submission.