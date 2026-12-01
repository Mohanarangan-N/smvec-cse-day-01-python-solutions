"""Calculate the newspaper agency's Sunday profit."""

from sys import stdin

copies, selling_price, copy_cost = map(int, stdin.read().split())
profit = copies * (selling_price - copy_cost) - 100
print(profit)
