"""Calculate gross and net salary."""

basic, hra, da, tax = map(int, input().split())
gross = basic + hra + da
net = gross - tax
print(f"Gross Salary: {gross} Net Salary: {net}")
