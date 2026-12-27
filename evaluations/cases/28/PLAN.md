# Stock allocation

Improve regression coverage of split(units, east_percent) before release. Whole units go to the east warehouse according to its percentage, rounded down. West receives the remainder. The returned pair is (east, west). Both inputs are nonnegative integers and percentages run from 0 through 100.

Only test_service.py is approved for changes. Use standard library unittest and exercise the public API.
