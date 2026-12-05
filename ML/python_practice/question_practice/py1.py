#1. User will input (3ages).Find the oldest one

age = []
for i in range(3):
    ages = int(input(f"Enter age{i}: "))
    age.append(ages)
print(max(age))


#2. Write a program that will convert celsius value to fahrenheit

c = float(input("Enter the temp(celcius)= "))
f = (c * 9/5) + 32
print(f"In farenheit: {f}")

#3. User will input (2numbers).Write a program to swap the numbers
a = int(input("Enter num 1: "))
b = int(input("Enter num 2: "))
temp = a
a = b
b = temp
print(f"{a} and {b}")

#4. Write a program that will give you the sum of 3 digits
def sum(a,b,c):
    f_sum = a+b+c;
    return f_sum;

a = int(input("enter a: "))
b = int(input("enter b: "))
c = int(input("enter c: "))

print(sum(a,b,c))

#5. reversing a num
num = 1234
rev = int(str(num)[::-1])
print(rev)

#6. num entered is odd or even
num = int(input("Enter a num: "))
if num % 2 == 0:
    print("Num is even")
else:
    print("num is odd")

#7. given year is leap year or not
year = int(input("Enter the num: "))
if(year % 4 == 0):
    if(year % 100 != 0):
        print("The given year is leap year")
    else:
        print("The given year is not leap year")
else:
    print("The given year is not leap year")

#8 Euclidean distance between two co-ordinates
a = (1,2)
b = (2,3)

dist = float(((a[0]-b[0])**2 + (a[1]-b[1])**2 )**0.5)
print(f"The euclidean dist: {dist}")

#9. Three angles making triangle or not
# the property of triangle is three angles sum must be equal to 180
sum = 0
for i in range(3):
    angle = float(input(f"Enter angle{i} = "))
    sum = sum + angle
if(sum == 180):
    print("They can form triangle")
else:
    print("They can't form triangle")

#10. take cost price and selling price and find loss or profit
cost_price = float(input("Enter the cost price"))
selling_price = float(input("Enter the selling price"))
op = selling_price - cost_price
if(op > 0):
    print("profit")
elif(op == 0):
    print("Break even")
else:
    print("loss")

#12. write a program to find the volume of the cylinder. also find the cost when, when the cost of 1 liter milk is 40rs
#volume of cylinder = pi * r^2 * l
pi = 3.1456
radius = float(input("Enter the radius of the cylinder: "))
length = float(input("Enter the height of the cylinder: "))
volume = pi * (radius**2) * length
print(f"Volume of the cylinder: {volume}")
print(f"Cost = {40 * volume}")
