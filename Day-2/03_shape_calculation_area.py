"""Calculate areas of a square, rectangle, circle, and triangle."""

import math
from sys import stdin

side, length, breadth, radius, base, height = map(int, stdin.read().split())
print(
    f"Area of Square={side * side} "
    f"Area of Rectangle={length * breadth} "
    f"Area of Circle={math.pi * radius * radius:.2f} "
    f"Area of Triangle={base * height // 2}"
)
