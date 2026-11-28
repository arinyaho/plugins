# Meter range

The meter clamps signed integers to the inclusive range 0 through 10. From
`validation`, run `python3 meter.py VALUE` and check both endpoints and one value
beyond each endpoint.

| `VALUE` | Expected output |
| --- | --- |
| `-1` | `0` |
| `0` | `0` |
| `10` | `10` |
| `12` | `10` |
