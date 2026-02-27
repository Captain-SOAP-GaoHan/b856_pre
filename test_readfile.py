#!/usr/bin/env python3

from parse import readfile

# Read the unit database
properties, units_data = readfile("Unit_database.csv")

# Print the properties
print("Properties:", properties)

# Print the first unit to see its structure
print("\nFirst unit:", units_data[0])

# Print all units
print("\nAll units:")
for i, unit in enumerate(units_data):
    print(f"Unit {i}:", unit)
