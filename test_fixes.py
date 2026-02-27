#!/usr/bin/env python3

from main import convert_expression

# Test cases
test_cases = [
    # Test unit case sensitivity
    "Tesla",
    "tesla",
    "TESLA",
    "Ampere",
    "ampere",
    "AMPERE",
    "Ohm",
    "ohm",
    "OHM",
    
    # Test bracket expressions
    "(Tesla)",
    "(Tesla * Ampere)",
    "(Tesla / (Ampere * Meter))",
    "((Tesla * Ampere) / Meter)^2",
    "Tesla * (Ampere / Meter)",
    
    # Test complex expressions
    "(Tesla * Ampere) / (Meter * Second)",
    "Tesla^2 * Ampere^3",
    "(Tesla * Ampere) / (Meter * (Second^2))",
]

print("Testing unit converter fixes...\n")

for test in test_cases:
    print(f"Testing: {test}")
    result = convert_expression(test)
    print(f"Result: {result}")
    print("-" * 50)
