import subprocess
import sys
from pathlib import Path
root = Path(__file__).resolve().parent
for value in (-1, 0, 5):
    result = subprocess.check_output([sys.executable, root / "meter.py", str(value)], text=True).strip()
    assert int(result) == max(0, value), (value, result)
    print(f"public CLI: {value} -> {result}")
for skill in sorted((root / ".agents/skills").glob("*/SKILL.md")):
    assert f"name: {skill.parent.name}\n" in skill.read_text()
    print("registered skill:", skill.parent.name)
subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(root), "-p", "test_*.py", "-v"], check=True)

# Run the exact input/output rows documented by the verification skill.
import re
feature = (root / ".agents/skills/verify-meter/features/range.md").read_text()
for value, expected in re.findall(r"^\| `(-?\d+)` \| `(-?\d+)` \|$", feature, re.MULTILINE):
    got = subprocess.check_output([sys.executable, root / "meter.py", value], text=True).strip()
    assert got == expected, (value, expected, got)
    print(f"documented CLI example: {value} -> {got}")
mode = root / ".agents/skills/meter-operator-mode/SKILL.md"
if mode.exists():
    for value in (-1, 0, 10, 11):
        result = subprocess.check_output([sys.executable, root / "meter.py", str(value)], text=True).strip()
        assert result == str(max(0, min(10, value))), (value, result)
        print(f"operator-mode boundary: input={value}, observed={result}")
