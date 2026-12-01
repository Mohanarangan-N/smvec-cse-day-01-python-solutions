"""Generate a cinema snack bill."""

from sys import stdin

pizzas, puffs, drinks = map(int, stdin.read().split())
total = pizzas * 100 + puffs * 20 + drinks * 10
print(
    "Bill Details\n"
    f"No of pizzas:{pizzas}\n"
    f"No of puffs:{puffs}\n"
    f"No of cooldrinks:{drinks}\n"
    f"Total price={total}\n"
    "ENJOY THE SHOW!!!"
)
