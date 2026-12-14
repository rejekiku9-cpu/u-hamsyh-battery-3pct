import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from helpers import LINE, validate

ok, reason = validate(LINE)
assert ok, f"validate(LINE) failed: {reason}"
print(f"Chars: {len(LINE.strip())}, Words: {len(LINE.strip().split())}")