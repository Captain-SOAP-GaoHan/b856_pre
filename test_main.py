#!/usr/bin/env python3

from main import convert_expression

# Test expressions
test_expressions = [
    # Test case sensitivity
    "T",
    "t",
    "Tesla",  # This should fail since the symbol is "T"
    "A",
    "a",
    "Ω",
    "ohm",
    
    # Test brackets
    "(T)",
    "(T * A)",
    "((T * A) / m)^2",
    "T * (A / m)",
    
    # Test complex expressions
    "(T * A) / (m * s)",
    "T^2 * A^3",
    "(T * A) / (m * (s^2))",
]

print("Testing main program...\n")

for expr in test_expressions:
    print(f"Input: {expr}")
    result = convert_expression(expr)
    print(f"Output: {result}")
    print("-" * 50)
