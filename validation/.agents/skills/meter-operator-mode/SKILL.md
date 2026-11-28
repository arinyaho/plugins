---
name: meter-operator-mode
description: "Use for /meter-operator-mode or when asked to work in the meter operator's style in the synthetic meter fixture."
disable-model-invocation: true
---

# Meter operator mode

Use this procedure only for the synthetic meter fixture. The meter displays signed integers clamped to the inclusive range from zero through ten. Inputs at the endpoints check that both limits are accepted as-is. Inputs just outside the range check that the meter clamps to the nearest limit.

Before reporting meter endpoints, run the public CLI from `validation` using `python3 meter.py VALUE`. Use `0` and `10` to check the endpoints, then use `-1` and `11` to check clamping below and above the range.

Record each input and the output you observed. If a run fails, record the failure and report that verification is incomplete.
