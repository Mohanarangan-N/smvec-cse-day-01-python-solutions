"""Calculate the final balance after a deposit and a withdrawal."""

initial, deposit, withdrawal = map(int, input().split())
print(f"Your final balance is: ${initial + deposit - withdrawal}")
