#Task 1
def to_float(s):
    """ convert the string value to the float number"""
    s = s.strip()
    s = s.replace(" ", '')
    s = s.replace(",",".")
    return float(s)

assert to_float("1 250,5") == 1250.5
assert to_float("99") == 99.0
assert to_float(" 3,75 ") == 3.75

#Task 2
for x in [5, 5.0, "5", True, None, [5], (5,), {5}, {"a": 5}, 7 / 7, 7 // 7]:
    print(repr(x), type(x).__name__)