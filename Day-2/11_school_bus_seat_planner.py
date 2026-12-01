"""Calculate buses required and empty seats on the final bus."""

import math

students, capacity = map(int, input().split())
buses = math.ceil(students / capacity)
empty_seats = buses * capacity - students
print(f"Total buses needed: {buses} Seats left in last bus: {empty_seats}")
