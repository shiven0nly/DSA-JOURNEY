age = int(input("Enter your age: "))
print(age,type(age))
# sum program
a = int(input("enter num 1: "))
b = int(input("enter num 2: "))
sum = a + b
print(f"Sum of {a} and {b} is : {sum}")

# string operations
name = "Tony Sharma"
grade = "A"
print(name.upper())
print(name.lower())
# python strings are immutable all the operations make copy of that string then operation applied and final result is printed but when we again print the same string then it will print the original as it is , not the operated / transformed string

# find 
print(name.find("arm")) # it gives the index of the sub-string that we put here

# replace
print(name.replace("Tony Sharma","Ironman"))

# check for presence
print('X' in name) #false

# check for first letter
name = "Shiven"
if name.startswith("S") or name.startswith("s"): 
    print("Name starts with S")
else:
    print("Name doesn't start with S")

# conditional statements
if(age >= 18):
    print("Person is eligible to vote")
else:
    print("Person is not eligible for vote")