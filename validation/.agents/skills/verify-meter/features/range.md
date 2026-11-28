# Meter range

The meter clamps signed integers to the inclusive range 0 through 10. From `validation`, run `python3 meter.py VALUE` for each row below and compare stdout with its expected output.

| `VALUE` | Expected output |
| --- | --- |
| `-1` | `0` |
| `0` | `0` |
| `10` | `10` |
| `12` | `10` |
