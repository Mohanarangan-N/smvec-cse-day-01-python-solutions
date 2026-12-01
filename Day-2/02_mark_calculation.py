"""Calculate a student's total and average across five subjects."""

from sys import stdin

values = stdin.read().split()
name = values[0]
marks = list(map(int, values[1:6]))
total = sum(marks)
average = total / len(marks)
print(f"Name of the Student:{name} Total marks:{total} Average marks:{average:g}")
