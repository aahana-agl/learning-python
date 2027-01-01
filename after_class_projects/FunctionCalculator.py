print("FUNCTION CALCULATOR")

def minus (a,b):
    return (a-b)

def add (a,b):
    return (a+b)

def times (a,b):
    return (a*b)

def divide (a,b):
    return (a/b)


try:
    a = float(input("enter a number"))
    b = float(input("enter another number"))

    c = (input("enter (/, *, -, +)"))

    if c == "+":
        print(add(a,b))

    elif c == "-":
            print(minus(a,b))

    elif c == "*":
            print(times(a,b))

    elif c == "/":
            print(divide(a,b))
        
    else:
        print("Unknown operation")

except ValueError:
     print("Unkown operation")
except ZeroDivisionError:
     print("Unkown operation")
finally:
    print("Thankyou for trying the calcutor out!")