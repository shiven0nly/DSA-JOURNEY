# complex datatypes : non-primitive datatypes

# list: collection of items
marks = [3,2,1]
sum = 0
for i in marks:
    sum = sum + i
print(sum)
# list ke andr kisi bhi type ke items ko store krwa skte hai

# length
len(marks)

# index values
print(marks[0]) # we get 3
print(marks[-1]) # we get last index value = 1 , 
# marks[-2] # we get second last index values

# slicing a list
#list[starting index: ending index] , ending index is not included
print(marks[0:2])

# list are mutable so , we can add the elements to list
# using append
marks.append(0)

#particular value per insert krna hai
marks.insert(0,5) # index 0 per = 5
print(marks)

print(5 in marks) # check 5 in marks or not?

## TUPLE : list but immutable
score = (1,3,5,6)
print(type(score))

## SET: unique items collection
marks = {1,2,3,5,1,3,5}
print(len(marks)) # print= 4

## Dict: key value pairs
# dict : {key : value}
marks = {"Shiven" : 98, "Rohan" : 99}
print(marks["Shiven"])