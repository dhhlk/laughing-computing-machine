#-----------------Python Calculator for...------------------#
#Robo Exhibition#


#---I am so happy! :)---#

def use_calculator():
    #Python Calculator
    print("\U0001F4A5 Welcome to Python Calculator \U0001F4A5")
    print("Type 'basic' for arithmetic maths or 'complex' for advanced maths or type 'table' for ables")
    print("Type 'stop' or 'break' at any time to exit.\n")

    #imports
    from time import sleep as s
    from math import sqrt, sin, cos, acosh, tanh, degrees, radians, ceil, floor, exp, log
    import sys
    from decimal import Decimal, getcontext

    #global variables
    math_range = 6
    getcontext().prec = 1000
    valid_operators = ("+", "-", "*", "÷", "÷÷", "%", "^", "^?")
    valid_ops = ("sqrt", "deg", "rad", "sin", "acosh", "cosh", "tanh", "fact", "logr", "comp", "ceil", "round", "floor", "cos", "exp")
    use_indian_format = False

    #definitions
    def fin(num):
        s = str(int(num))
        if len(s) <= 3:
            return s
        else:
            last3 = s[-3:]
            rest = s[:-3]
            parts = []
            while len(rest) > 2:
                parts.append(rest[-2:])
                rest = rest[:-2]
            if rest:
                parts.append(rest)
            return ','.join(parts[::-1]) + ',' + last3

    def finwd(num):
        s = f"{num}"
        if '.' in s:
            int_part, dec_part = s.split('.')
        else:
            int_part, dec_part = s, ''
        int_part_formatted = fin(int_part)
        if dec_part:
            return f"{int_part_formatted}.{dec_part}"
        else:
            return int_part_formatted

    def format_result(res):
        try:
            if use_indian_format:
                if isinstance(res, float):
                    return finwd(round(res, 6))
                else:
                    return fin(res)
            else:    
                if isinstance(res, float):
                    return f"{res:,.6f}"
                return f"{res:,}"
        except:
            return str(res)

    def is_num(val):
        if val.lower() in ["stop", "break"]:
            print("\U0001F44B Exiting Calculator...")
            sys.exit()
        try:
            return float(val)
        except ValueError:
            return None

    def ask():
        while True:
            num1 = is_num(input("Enter the 1st number: "))
            if num1 is None:
                print("❓❓ Error: Not a number.")
                continue
            break
        while True:
            num2 = is_num(input("Enter the 2nd number: "))
            if num2 is None:
                print("❓ ❓ Error: Not a number.")
                continue
            break
        while True:
            operator = input("Enter an operator [ +, -, *, ÷, ÷÷(floor div), %, ^, ^?(logarithm base)  ] ").strip()
            if operator not in valid_operators:
                print("\nInvalid operator. Try again from the list given.\n")
                continue
            break
        return num1, num2, operator

    def ask2():
        while True:
            global math_range
            num3 = is_num(input("Enter a number: "))
            if num3 is None:
                print("❓ ❓ Error: Not a number.")
                continue
            break
        while True:
            op = input("Enter an operator =  sqrt, deg, rad, sin, acosh, cosh, tanh, fact, logr, comp, ceil, round, floor, cos, exp: ").strip()
            if op not in valid_ops:
                print("\nInvalid operator. Try again from the list given.\n")
                continue
            break
        return num3, op

    def ask3():
        while True:
            raw = input("How many multiples? (Default is 10): ")
            upto = 10 if raw.strip() == "" else is_num(raw)

            if isinstance(upto, (int, float)) and upto > 0 and upto.is_integer():
                upto = int(upto)
                break
            else:
                print("❌ Enter a valid positive whole number.")
        while True:
            num4 = is_num(input("Enter a number to generate table for: "))
            if num4 is None:
                print("❓ ❓ Error: Not a number.")
                continue
            break
        return num4, upto

    def fact(n):
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    def rpow(a, b):
        return pow(a, b)

    def rcosh(x):
        return (pow(2.718281828459045, x) + pow(2.718281828459045, -x)) / 2

    def rexp(x):
        return exp(x)

    def ln(x):
        return log(x)

    def excl(msg):
        print(msg)

    #main calculator program
    while True:
        try:
            co = input("\n👉 Do you want to do 'basic' or 'complex' maths? OR Do you want tables of any number? (type 'table')\n Type 'f in' to switch to Indian num system format\n Type 'f int' to switch back.\n[type 'break' / 'stop' to exit] ").lower()
            #set range
            if co.startswith("set range"):
                parts = co.split()
                if len(parts) == 3 and parts[0] == "set" and parts[1] == "range":
                    try:
                        new_range = int(parts[2])
                        if new_range < 0:
                            print("❌ Math range must be a positive integer.")
                        else:
                            math_range = new_range
                            print(f"✅ Math range updated to {math_range}")
                    except ValueError:
                        print("❌ That wasn’t a valid number. Please use an integer.")
                else:
                    print("❌ Invalid syntax. Use: set range <integer>")
                continue
            #num sys format
            if co.startswith("f "):
                choice = co.split()[1].lower()
                if choice in ["indian", "in"]:
                    use_indian_format = True
                    print("✅ Number format set to Indian.")
                elif choice in ["international", "int"]:
                    use_indian_format = False
                    print("✅ Number format set to International.")
                else:
                    print("❌ Unknown format. Use 'format indian' or 'format international'.")
                continue

            #basic block
            elif co == "basic":
                num1, num2, operator = ask()
                try:
                    result = None
                    if operator == "+":
                        result = num1 + num2
                    elif operator == "-":
                        result = num1 - num2
                    elif operator == "*":
                        result = num1 * num2
                    elif operator == "÷":
                        if num2 == 0:
                            raise ZeroDivisionError("Cannot divide number by zero")
                        result = num1 / num2
                    elif operator == "%":
                        result = num1 % num2
                    elif operator == "^":
                        result = rpow(num1, num2)
                    elif operator == "÷÷":
                        if num2 == 0:
                            raise ZeroDivisionError("Cannot divide number by zero")
                        result = num1 // num2
                    elif operator == "^?":
                        if num1 <= 0 or num2 <= 0 or num2 == 1:
                            raise ValueError("Invalid log input. Both numbers must be > 0 and base ≠ 1.")
                        result = log(num1, num2)
                    else:
                        print("Not an operator")
                        continue
                    print("🧠 Calculating……")
                    s(2)
                    print("✅ Result:", format_result(result))
                except (ZeroDivisionError, OverflowError, ValueError) as e:
                    print("❌", e)
                s(2)

            #complex block
            elif co == "complex":
                num3, op = ask2()
                try:
                    ans = None
                    if op == "sqrt":
                        if num3 < 0:
                            raise ValueError("Square root is not defined for negative numbers.")
                        ans = sqrt(num3)
                    elif op == "deg":
                        ans = degrees(num3)
                    elif op == "rad":
                        ans = radians(num3)
                    elif op == "acosh":
                        if num3 < 1:
                            raise ValueError("acosh is only defined for numbers ≥ 1")
                        ans = acosh(num3)
                    elif op == "cosh":
                        ans = rcosh(num3)
                        print(len(str(int(num3))))  
                        if abs(num3) > 50:
                            raise OverflowError("Math_range Error.")
                    elif op == "sin":
                        ans = sin(num3)
                    elif op == "tanh":
                        ans = tanh(num3)
                    elif op == "fact":
                        if num3 < 0 or not float(num3).is_integer():
                            raise ValueError("Factorial only works with non-negative integers.")
                        if num3 > 5000:
                            raise ValueError("⚠️ Too large! Try a number ≤ 5000 to prevent overload.")
                        ans = fact(int(num3))
                    elif op == "logr":
                        if num3 <= 0:
                            raise ValueError("Logarithm only defined for positive numbers.")
                        ans = ln(num3)
                    elif op == "comp":
                        ans = complex(num3)
                    elif op == "ceil":
                        ans = ceil(num3)
                    elif op == "round":
                        ans = round(num3)
                    elif op == "floor":
                        ans = floor(num3)
                    elif op == "cos":
                        ans = cos(num3)
                    elif op == "exp":
                        ans = rexp(num3)            
                    print("🧠 Calculating……")
                    s(2)
                    print("✅ Result:", format_result(ans))
                except ValueError as e:
                    print(f"Math Error: {e}")
                s(2)

            #table block
            elif co == "table":
                num, upto = ask3()
                if upto > 1000:
                    print("⚠️ That's too many rows to display in the terminal. Please use a number ≤ 1000.")
                    continue
                print(f"📊 Multiplication Table for {int(num) if num.is_integer() else num} up to {upto}:")
                for i in range(1, upto + 1):
                    result = num * i
                    print(f"{int(num) if num.is_integer() else num} × {i} = {format_result(result)}")

            #ender block
            elif co in ["break", "stop"]:
                print("👋Thank you for using Python Calculator")
                break
            else:
                print("❌ Invalid input. Please enter 'basic' or 'complex' or type 'stop' or 'break' to exit.")
        except KeyboardInterrupt:
            print("\n👋 Calculator stopped by user.")
            break
