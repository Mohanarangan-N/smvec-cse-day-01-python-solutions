"""Calculate simple interest, amount, discount, and final settlement."""

from sys import stdin

principal, rate, years = map(int, stdin.read().split())
interest = principal * rate * years / 100
amount = principal + interest
discount = interest * 0.02
settlement = amount - discount
print(f"{interest:.2f} {amount:.2f} {discount:.2f} {settlement:.2f}")
