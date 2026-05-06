import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from service import calculate_total, normalize_discount

assert normalize_discount("10") == 10
assert calculate_total(100, 2, "10") == 190
assert calculate_total(100, 2, "") == 200
assert calculate_total(100, 2, None) == 200
print("sandbox validation passed")
