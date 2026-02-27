import re

# patterns

NUM = "^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+\-]?\d+)?"
UNIT = "^[a-zA-ZΩ]+"

OP = "^[\\*/\\^]"

BRACKETS = "^\\(.+\\)"

def parse(expr):
    expr = expr.strip()
    parts = []
    while len(expr)>0:
        # Check for opening bracket
        if expr[0] == '(':
            # Find matching closing bracket
            count = 1
            end_idx = 1
            while end_idx < len(expr) and count > 0:
                if expr[end_idx] == '(':
                    count += 1
                elif expr[end_idx] == ')':
                    count -= 1
                end_idx += 1
            
            if count != 0:
                print("ERROR: Mismatched brackets")
                return False
            
            # Parse the content inside the brackets
            bracket_content = expr[1:end_idx-1]
            parts.append(parse(bracket_content))
            expr = expr[end_idx:].strip()
        else:
            # Check for other patterns
            match = ""
            for reg in [NUM, UNIT, OP]:
                if match := re.match(reg, expr):
                    break
            if match:
                parts.append(expr[:match.end()])
                expr = expr[match.end():].strip()
            else:
                print("ERROR")
                return False

    return parts

INT = "^[+-]?\d+([eE][+\-]?\d+)?$"

def readfile(filename):
    units = []
    properties = []
    
    with open(filename, encoding='utf-8') as f:
        properties = f.readline().strip().split(',')
        for line in f:
            spline = line.split(',')
            unit = {}
            for i in range(len(properties)):
                item = spline[i].strip()
                if re.match(INT, item):
                    item = int(item)
                elif item.isnumeric():
                    item = float(item)
                elif item == '':
                    item = 0
                unit[properties[i]] = item
            units.append(unit)

    return properties, units


