"""Read and format the five values for the statement execution problem."""

import sys

values = sys.stdin.read().split()
number = int(values[0])
decimal = float(values[1])
character = values[2]
first_string = values[3]
remaining_string = " ".join(values[4:])

print(
    f"Integer is {number} Float is {decimal} Character is {character} "
    f"Strings are {first_string} and {remaining_string}"
)
