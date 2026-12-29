def minus (a,b):
    return (a-b)

def add (a,b):
    return (a+b)

def times (a,b):
    return (a*b)

def divide (a,b):
    return (a/b)

# value error aka try and exept
try:
    a = int(input("enter a number"))
    b = int(input("enter another number"))

    c = (input("enter (/, *, -, +)"))

    if c == "+":
        print(add(a,b))

    elif c == "-":
            print(minus(a,b))

    elif c == "*":
            print(times(a,b))

    elif c == "/":
            print(divide(a,b))

except ValueError:
     print("Vailid numbers")
except ZeroDivisionError:
     print("valid numbers")
