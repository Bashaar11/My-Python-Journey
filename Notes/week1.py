###################### Printing ######################
print("Hello World")
###################### Input ######################
name = input("Enter your name")
###################### Variables ######################
### To get ID of a variable
x = 10
print(id(x))
x = 20.5
print(id(x))
###################### Data Types ######################
### To get type a variable
print(type(x))
type(x)
###################### Operators ######################
##### Arithmetic Operators
num1 = int(input("First Number"))
num2 = float(input("Second Number"))
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
print(num1 % num2)
print(num1 + num2)
##### Power Operators
number = int(input("Enter a number"))
power = int(input("Enter a power"))
print(number ** power)
##### Assignment Operators
dividend = int(input("Enter a dividend"))
divisor = int(input("Enter a divisor"))
print(dividend % divisor)
######### Comparison Operators
comparisonOperator = 10
# > ===> greater than
print(comparisonOperator > 5) #False
# < ===> less than
print(comparisonOperator < 5) #True
# >= ===> greater than or equal to
print(comparisonOperator >= 5) #True
# <= ===> less than or equal to
print(comparisonOperator <= 5) #False
# == ===> equal to
print(comparisonOperator == 5) #False
# != ===> not equal to
print(comparisonOperator != 5) #True


##### Logical Operators
logicalOperator = 20
# and
print(logicalOperator > 10 and logicalOperator < 30) #True
# or
print(logicalOperator > 10 or logicalOperator < 10) #True
# not
print(not logicalOperator > 10 and logicalOperator < 30) #False
print(logicalOperator > 10 and not logicalOperator < 10) #True
print(logicalOperator > 10 or not logicalOperator < 10) #True


##### Membership Operators
var1 = "Hello World"
# in
print("Hello" in var1) #True
print("Yello" in var1) #False
print("o" in var1) #True
print("O" in var1) #False
# not in
print("Hello" not in var1) #False
print("Yellow" not in var1) #True
print("o" not in var1) #False
print("O" not in var1) #True

##### Identity Operators
identityOperator1 = 103
identityOperator2 = 10
#### IS and IS NOT will check both, type and value of the variable.
# is
print(identityOperator1 is identityOperator2) #False
# is not
print(identityOperator1 is not identityOperator2) #True
# id
#### If both variables has  same value then they will have same id otherwise they will have different id.
print(id(identityOperator1))
print(id(identityOperator2))
# type
print(type(identityOperator1))
print(type(identityOperator2))


###################### Strings ######################
##### Multiline Strings
string = "Hello\n my name is Bashaar." # It will send string to next line from "my name"
string2 = """Hello
my name is Bashaar."""
print(string)
print(string2)
print(len(string)) # It will return length of string.
index = string.index("H") # It will return index of first H in string.


######### Array
array = [1.5, 2, "Bashaar", 4, True]
print(array)
print(array[0]) # It will return first index of array.
print(len(array)) # It will return length of array.


##### String Slicing
stringToSlice = "123456789"
print(stringToSlice[3]) # Without semicolon it will return 3rd index.
print(stringToSlice[:3]) # It will return first 3 index.
print(stringToSlice[3:]) # It will remove first 3 index.
print(stringToSlice[1:3]) # It will return from 1 index to 3 index but not including 3rd index.
print(stringToSlice[0:3:2]) # Number on 2 (last number) index will be skipped.
print(stringToSlice[::-1]) # It will reverse string or array.
print(stringToSlice[-4]) # It will return -4 index.
print(stringToSlice[:-3]) # It will remove from last 3 index.
print(stringToSlice[:-1:]) # It will remove from last index.
print(stringToSlice[:]) # SemiColon at start will start from 0 and end will be last index and only semicolon will return whole string.


######### Methods
stringMethods = "heLlO woRlD"
## Capitalize
print(stringMethods.capitalize()) # It will capitalize first letter of string.
print(stringMethods.title()) # It will capitalize first letter of each word.
## UpperCase
print(stringMethods.upper()) # It will capitalize all letters.
## LowerCase
print(stringMethods.lower()) # It will lowercase all letters.
## Sorted
print(sorted(stringMethods)) # It will sort in alphabetic order.
## Join
print("x".join(stringMethods)) # It will add x after every letter.
## Find
print(stringMethods.find("L")) # It will return index of first L.