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

#Task 3
def is_number(s):
    try: 
        float(s)
        return True
    except ValueError:
        return False

assert is_number("12.5") and is_number("-3") and is_number("1e3")
assert not is_number("abc") and not is_number("")

#Task 4
def clean_sum(amounts):
    total = 0.0
    count = 0
    for num in amounts:
        if is_number(num):
            total += float(num)
        else: count+=1
    return(total, count)

assert clean_sum(['100', '250.5', 'abc', '', '49.5']) == (400.0, 2)

#Task 5
def to_tiyn(amount):
    return round(amount * 100)

assert to_tiyn(19.99) == 1999
assert to_tiyn(0.1 + 0.2) == 30

#Task 6

def daily_returns(prices):
    profit=[]
    for i in range(1, len(prices)):
        profit.append((prices[i]-prices[i-1])/prices[i-1])
    return profit

assert daily_returns([100,110,99]) == [0.1, -0.1]