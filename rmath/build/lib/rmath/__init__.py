from decimal import Decimal, getcontext
import math

getcontext().prec = 100
def fact(num3):
    acc = 1
    while num3 > 0:
        acc *= num3
        num3 -= 1
    return acc

def rcosh(x):
    x = Decimal(x)
    return (x.exp() + (-x).exp()) / 2

def avg(*values):
    if not values:
        return 0
    total = sum(values)
    result = total / len(values)
    print(result)
    return result

def rpow(base, exponent):
    base = Decimal(base)
    exponent = Decimal(exponent)
    return base ** exponent

def rexp(num):
    num = Decimal(num)
    return num.exp()

def ln(x):
    x = Decimal(x)
    return x.ln()

def log(x, base=10):
    x = Decimal(x)
    base = Decimal(base)
    return x.ln() / base.ln()

def orad(degrees):
    return Decimal(degrees) * Decimal(math.pi) / Decimal(180)

def rsine(deg):
    rad = orad(deg)
    return Decimal(math.sin(float(rad)))

def rtanh(x):
    x = Decimal(x)
    ex = x.exp()
    enx = (-x).exp()
    return (ex - enx) / (ex + enx)

