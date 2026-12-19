try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: \n"))
    result= num1/num2
    print("result is: ",result)
except ZeroDivisionError:
    print("Division by zero is error !!")
except ValueError:
    print("Plese enter valid whole numbers")
except:
    print("wrong input")
else:
    print("No exeptions")
finally:
    print('This will execute no matter what')