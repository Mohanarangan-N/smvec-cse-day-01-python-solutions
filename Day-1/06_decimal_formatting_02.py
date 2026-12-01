"""Show a value truncated and rounded to two decimal places."""

import math

value = float(input())
truncated = math.trunc(value * 100) / 100
print(f"{truncated:.2f} {value:.2f}")
