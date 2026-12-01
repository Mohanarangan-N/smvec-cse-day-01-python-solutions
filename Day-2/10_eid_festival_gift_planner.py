"""Calculate total gifts and their total cost."""

relatives, extra_gifts, price = map(int, input().split())
gifts = relatives + extra_gifts
print(f"Total gifts: {gifts} Total cost: ${gifts * price}")
