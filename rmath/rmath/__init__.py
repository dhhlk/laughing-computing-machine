from decimal import Decimal
def fact(num3):
    acc = 1
    while num3 > 0:
        acc *= num3
        num3 -= 1
    return acc

def cosh_deci(x):
    x = Decimal(x)
    return (x.exp() + (-x).exp()) / 2

def avg(*values):
    if not values:
        return 0
    total = sum(values)
    result = total / len(values)
    print(result)
    return result
