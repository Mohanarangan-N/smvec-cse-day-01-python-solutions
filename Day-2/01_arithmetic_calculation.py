"""Print basic arithmetic results for two integers."""

from sys import stdin

a, b = map(int, stdin.read().split())
print(f"Addition={a + b} Subtraction={a - b} Multiplication={a * b} Division={a // b} Modulo={a % b}")
