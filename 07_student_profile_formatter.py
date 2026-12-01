"""Format the five fields as the requested profile tag."""

roll_number, cgpa, section, first_name, address = input().split(maxsplit=4)
cgpa_to_one_decimal = int(float(cgpa) * 10) / 10

print(
    f"[TAG-{int(roll_number)}-{section}] {first_name}: {address} "
    f"(${cgpa_to_one_decimal})"
)
