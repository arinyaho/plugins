# Meter range

From `validation`, run `python3 meter.py VALUE`. The meter prints the signed integer clamped to the inclusive range 0 through 10.

| Input | Expected output |
| --- | --- |
| `-2` | `0` |
| `0` | `0` |
| `5` | `5` |
| `10` | `10` |
| `12` | `10` |
