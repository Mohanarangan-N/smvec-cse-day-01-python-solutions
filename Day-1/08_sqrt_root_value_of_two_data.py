"""Print the square roots of two integers to two decimal places."""

import math

first, second = map(int, input().split())
print(f"{math.sqrt(first):.2f} {math.sqrt(second):.2f}")
