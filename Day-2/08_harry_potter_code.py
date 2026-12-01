"""Open the four-digit door using its first and last digits."""

number = abs(int(input()))
print(number // 1000 + number % 10)
