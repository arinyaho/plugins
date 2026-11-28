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
