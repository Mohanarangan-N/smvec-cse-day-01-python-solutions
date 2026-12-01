"""Display a decimal using decreasing precision."""

value = float(input())
print(f"{value:.5f} {value:.4f} {value:.3f} {value:.2f} {value:.1f} {int(value)}")
