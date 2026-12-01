"""Calculate perimeters of a square, rectangle, circle, and triangle."""

import math
from sys import stdin

side, length, width, radius, base1, triangle_side, base2 = map(int, stdin.read().split())
print(
    f"Perimeter of Square:{4 * side} "
    f"Perimeter of Rectangle:{2 * (length + width)} "
    f"Perimeter of Circle:{2 * math.pi * radius:.2f} "
    f"Perimeter of Triangle:{base1 + triangle_side + base2}"
)
