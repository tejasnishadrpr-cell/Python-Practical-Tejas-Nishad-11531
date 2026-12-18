import math

history = []

try:
    a = float(input("Enter first number: "))
    op = input("Enter operation (+,-,*,/,**,sqrt,log,sin,cos): ")

    if op in ['sqrt', 'log', 'sin', 'cos']:
        if op == 'sqrt':
            if a < 0:
                raise ValueError("Negative square root")
            result = math.sqrt(a)
        elif op == 'log':
            result = math.log(a)
        elif op == 'sin':
            result = math.sin(math.radians(a))
        else:
            result = math.cos(math.radians(a))

    else:
        b = float(input("Enter second number: "))

        if op == '+': result = a+b
        elif op == '-': result = a-b
        elif op == '*': result = a*b
        elif op == '/': result = a/b
        elif op == '**': result = a**b
        else: raise ValueError("Invalid operation")

    history.append((a, op, result))
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except OverflowError:
    print("Number too large")

except ValueError as e:
    print("Error:", e)

else:
    print("Calculation successful")

finally:
    print("Audit: Calculator operation completed")
    print("History:", history)