#!/usr/bin/env python3

from main import convert_expression

# Test cases using actual symbols from the database
test_cases = [
    # Test unit symbols
    "T",  # Tesla
    "A",  # Ampere
    "Ω",  # Ohm
    "ohm",  # Ohm (alternate)
    
    # Test bracket expressions with symbols
    "(T)",
    "(T * A)",
    "(T / (A * m))",
    "((T * A) / m)^2",
    "T * (A / m)",
    
    # Test complex expressions
    "(T * A) / (m * s)",
    "T^2 * A^3",
    "(T * A) / (m * (s^2))",
]

print("Testing unit converter with symbols...\n")

for test in test_cases:
    print(f"Testing: {test}")
    result = convert_expression(test)
    print(f"Result: {result}")
    print("-" * 50)
