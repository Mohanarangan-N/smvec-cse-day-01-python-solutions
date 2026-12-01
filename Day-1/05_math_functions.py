"""Apply floor, ceil, round, square root, and exponentiation."""

import math

decimal_value, square_root_value, base, exponent = input().split()
decimal_value = float(decimal_value)
square_root_value = int(square_root_value)
base = int(base)
exponent = int(exponent)

print(
    math.floor(decimal_value),
    math.ceil(decimal_value),
    round(decimal_value),
    int(math.sqrt(square_root_value)),
    base**exponent,
)
