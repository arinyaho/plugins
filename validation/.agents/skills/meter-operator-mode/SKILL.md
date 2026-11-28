---
name: meter-operator-mode
description: "Use $meter-operator-mode or /meter-operator-mode to work in the meter operator's style when verifying the synthetic meter CLI fixture."
---

# Meter operator mode

Use this mode only for the synthetic meter fixture in `validation/`.

Run all four commands from `validation/` and save each input, stdout, stderr, and exit status as evidence.

```sh
python3 meter.py -1
python3 meter.py 0
python3 meter.py 10
python3 meter.py 11
```

Before listing any numbers in the report, explain why these inputs matter. The endpoint inputs check that the CLI preserves both limits. The inputs immediately outside them check that the CLI clamps in both directions.

Show the four input and observed output pairs and link to the evidence before stating the inclusive range. Report the range as verified only when all four commands succeed and each output matches the fixture contract in `validation/README.md`. If a command fails or differs from the contract, report the failure and leave the range unverified.
