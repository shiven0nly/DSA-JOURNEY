# calculator
a = float(input("Enter 1st num: "))
op = input("enter the operation: ")
b = float(input("Enter 2nd num: "))

if(op == "+"):
    print(f"{a} + {b} = {a+b}")
elif(op == "-"):
    print(f"{a} - {b} = {a-b}")
elif(op == "*"):
    print(f"{a} * {b} = {a*b}")
elif(op == "+"):
    print(f"{a} % {b} = {a%b}")
elif(op == "**"):
    print(f"{a} ** {b} = {a**b}")
elif(op == "/"):
    print(f"{a} / {b} = {a/b}")
else:
    print("Enter valid operator")