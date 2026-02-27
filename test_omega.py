#!/usr/bin/env python3

import re
from parse import UNIT

# Test if Ω matches the UNIT regex
omega = "Ω"
match = re.match(UNIT, omega)
print(f"Does '{omega}' match UNIT regex? {match is not None}")
if match:
    print(f"Matched: {match.group()}")

# Test other units
units = ["T", "A", "ohm", "Ω"]
for unit in units:
    match = re.match(UNIT, unit)
    print(f"'{unit}' matches: {match is not None}")
