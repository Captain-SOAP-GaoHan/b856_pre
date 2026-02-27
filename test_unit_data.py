#!/usr/bin/env python3

from parse import readfile

# Read the unit database
properties, units_data = readfile("Unit_database.csv")

# Print the units to see how they're stored
print("Units in database:")
for unit in units_data:
    print(f"Name: {unit['Name']}, Symbol: '{unit['Symbol']}', Alternate Symbol: '{unit['Alternate Symbol']}'")

# Check if Ω is present
print("\nLooking for Ω:")
for unit in units_data:
    if unit['Symbol'] == 'Ω' or unit['Alternate Symbol'] == 'Ω':
        print(f"Found Ω in {unit['Name']}")
