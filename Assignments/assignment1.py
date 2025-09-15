####################### First Assignment #######################

##### Reverse and Slice #####
name = str(input("Enter your name: "))
print(name[::-1])
print(name[1:4])


##### Full Name Formatter #####
firstName = str(input("Enter your first name: "))
lastName = str(input("Enter your last name: "))
fullName = firstName + " " + lastName
print(fullName.upper())
print(fullName.lower())


##### Strings Length Mulitplier #####
string = str(input("Enter first string"))
string2 = str(input("Enter second string"))

stringLength = len(string) * len(string2)
print(stringLength)


##### Simple Slicing Formatter #####
var = "PythonIsAwesome"

print(var[:6])
print(var[6:8])
print(var[-7:])

##### Custom Math Expression #####
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

sumOfTwoNumbers = num1 + num2
result = sumOfTwoNumbers * num3
print("The final result is:", result)
