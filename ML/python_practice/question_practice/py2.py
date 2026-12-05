# check whether the number is armstrong or not
# armstrong number = 153 = 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153

# a = int(input("enter num 1: "))
# b = int(input("enter num 2: "))
# c = int(input("enter num 3: "))

# cube = a**3 + b**3 + c**3
# str_num = int(str(a) + str(b) + str(c))
# if(cube == str_num):
#     print("Its an armstrong num")
# else:
#     print("nope")    

#Total num of dogs and chicken when the user will provide the value of total heads and legs
# total_heads = int(input("Enter the total heads: "))
# total_legs = int(input("Enter the total legs: "))


# dog_heads = int(total_legs / 4)
# chicken_heads = int((total_legs - dog_heads*4) / 2)
# while True:
#     final_heads = dog_heads+chicken_heads
#     if(final_heads != total_heads):
#         dog_heads -= 1
#         chicken_heads = int((total_legs - dog_heads*4) / 2)
#     elif(final_heads == total_heads):
#         break
    
# print(f"Total dogs = {dog_heads} , Total chickens = {chicken_heads}")

# Write a program that can multiply 2 numbers provided by the user without *

# num = int(input("Enter the num: "))
# sum = 0
# for i in range(num):
#     sum = sum + num
# print(f"Square of {num} is = {sum}")

# find the hcf of 2 numbers
a = int(input("Enter num1: "))
b = int(input("Enter num2: "))

while b != 0:
   c = a % b 
   a = b
   b = c
print(a)