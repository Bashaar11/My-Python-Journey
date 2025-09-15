###################### Conditions ######################
### integar can be compared with float
### integar can't be compared with string and boolean
### integar can be compared using == with any type

a, b = 10, 30
c = 40
######### IF ELSE ELIF
if a > b:
    print("A is greater than B")
elif a == b:
    print("A is equal to B")
else:
    print("B is greater than A")
    
######### WHILE LOOP
d = 0
while d <= 5:
    print(d)
    d += 1
else:
    print("Loop is finished")
    
    
######### Short Hand IF ELSE
print("A is greater than B") if a > b else print("B is greater than A")


######### Logical Operators
if a > b and c > b:
    print("A is greater than B and C is greater than B")
elif a > b or c > b:
    print("A is greater than B or C is greater than B")
elif not a > b and c > b:
    print("A is greater than B or C is greater than B")
else:
    print("A is greater than B and C is greater than B")
    
    
###################### Triangles ######################
input1 = int(input("Enter first side of triangle"))
input2 = int(input("Enter second side of triangle"))
input3 = int(input("Enter third side of triangle"))
######### Equilaterol Triangle
# All sides are equal
if input1 == input2 == input3:
    print("Equilaterol Triangle")
######### Scalene Triangle
# Two sides are equal
elif input1 == input2 or input2 == input3 or input1 == input3:
    print("Scalene Triangle")
######### Isosceles Triangle
# All sides are unequal
else:
    print("Isosceles Triangle")
    
    
######### To Find Maximum and Minimum Number
maximumNum = max(input1, input2, input3)
minimumNum = min(input1, input2, input3)
print(maximumNum)
print(minimumNum)

    
######### Nested IF ELSE
marks = int(input("Enter your marks"))
if marks >= 85:
    if marks >= 90:
        print("Grade A")
    else:
        print("Grade B")
else:
    print("Fail")
    
    
######### Pass Statement
pass1 = 10
pass2 = 20


###################### Loops ######################
loop1 = 0

######### For Loop
# It will run from first number to last number (9) before second number (10).
for loop1 in range(5, 10):
    loop1+=1
    print(loop1)
# Second Method For Range
# I twill run from 0 to 9
for loop2 in range(10):
    loop2+=1
    print(loop2)
# Third Method For Range
# I twill run from 0 to 9
fruits = ["Apple", "Banana", "Cherry"]
for loop3 in fruits:
    print(loop3)

# It will skip 3 numbers after every time and will jump to 4th number whenever loop will run.
for loop4 in range(0, 10, 4):
    loop4+=1
    print(loop4)
# It will return 1-10 in reverse.
for loop5 in range(10, 1, -1):
    loop5
    print(loop5)
    
###CONTINUE
# continue will skip the current iteration and will move to the next iteration.
for loop6 in range(0, 10):
    if loop6 == 5:
        continue
    print(loop6)
    
###BREAK
# break will stop the loop.
for loop7 in range(10, 9, -1):
    if loop7 == 5:
        break
    print(loop7)
    
###PASS
# pass will do nothing and will continue to the next iteration.
for loop8 in range(10, 9, -1):
    if loop8 == 5:
        pass
    print(loop8)


###STARTSWITH
names = ["Alice", "Bob", "Charlie", "David"]
for i in names:
    if i.startswith("A"):
        print(f"{i} starts with A")
    else:
        print(f"{i} does not start with A")
        

######### While Loop
j = 0
while j < 5:
    print(j)
    j += 1
    
    
###################### Lists ######################
list1 = ["Bashaar", 1, "Apple", 2.5]
print(list1[2])
num1 = 32
num2 = 64
num3 = 12.34
list10 = ["Bashaar", "Ammar", "Bashaar"]

### Finding Biggest Number
print(max(num1, num2))  # Output: 64

### Finding Smallest Number
print(min(num1, num2))  # Output: 32

### Adding Numbers
print(sum([num1, num2]))  # Output: 96

### Rounding Numbers
print(round(num3, 1)) # Output: 12.3

### Deleting Duplicate Values
print(set(num3)) # Output: ["Bashaar", "Ammar"]

# Adding in list
# (append will add element to end in the list).
list1.append("Grapes")

# Adding in list in specific index
# (insert will add element to given index in the list).
list1.insert(3,"Mango")
print(list1)

# Removing from list 
# (remove will delete given element).
list1.remove("Apple")
print(list1)

# Adding multiple elements in theend of list
# (extend will add multiple elements to the list).
list1.extend(["Orange", "Banana"])

# Replacement in list
# (replace value at a specific index).
list1[0] = "New Name"

# Count occurrences of an element in the list
# (count will return the number of times an element is present in the list).
print(list1.count("Banana"))

# Finding index of an element in the list
# (index will return the index of the first occurrence of an element in the list).
index_of_banana = list1.index("Banana")

# Removing last element from the list
# (pop will remove the last element from the list and return it).
removed_element = list1.pop()

# Reverse the list
# (reverse will reverse the order of elements in the list).
list1.reverse()

# Deleting an element from the list by index
# (delete will remove the element at the specified index).
del list1[1]

# Clearing the list
# (clear will remove all elements from the list).
list1.clear()

# Sorting the list
# (sort will sort the list in ascending order).
# Note: This will only work for lists containing elements of the same type (e.g., all integers or all strings).
list2 = [3, 1, 4, 2]
list2.sort()



######### Slicing
list1[1:3]  # This will return elements from index 1 to 2 (3 is excluded)
list1[:2]   # This will return elements from start to index 1
list1[2:]   # This will return elements from index 2 to end
list1[-2:]  # This will return last two elements