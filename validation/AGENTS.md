# Meter fixture rules

| Rule | Enforcement |
| --- | --- |
| The meter CLI displays signed integers clamped to the inclusive range 0 through 10. | `test_display.py` runs `meter.py` as a CLI at both endpoints, just beyond each endpoint, and inside the range. `verify_delivery.py` discovers and runs the test. |
