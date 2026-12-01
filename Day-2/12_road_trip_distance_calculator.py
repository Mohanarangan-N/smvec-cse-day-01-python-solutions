"""Calculate road-trip distance after accounting for stops."""

total_hours, stop_hours = map(float, input().split())
distance = (total_hours - stop_hours) * 60
print(f"The total distance traveled is: {distance:.2f} km")
