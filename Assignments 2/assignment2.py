############# Program 1 #############
# String concatination
firstName = "Hafiz"
lastName = "Bashaar"
print(firstName + " " + lastName)


############# Program 2 #############
# Print user full name
userFirstName = input("Enter your first name: ")
userLastName = input("Enter your last name: ")

print("Your name is", userFirstName.capitalize(), userLastName.capitalize())


############# Program 3 #############
# Check if numbers are equal
program3Num1 = int(input("Enter first number: "))
program3Num2 = int(input("Enter second number: "))
if program3Num1 == program3Num2:
    print("Numbers are equal")
elif program3Num1 != program3Num2:
    print("Numbers are not equal")
else:
    print("Please enter a number")


############# Program 4 #############
# Check user's age and height
age = int(input("Enter Your Age: "))
weight = int(input("Enter Your Weight: "))

if age <= 18 and weight >= 30:
    print("You are a Fat Kid")
elif age <= 18 and weight <= 30:
    print("You are a Smart Kid")
elif age >= 18 and weight >= 70:
    print("You are a Fat Guy")
elif age >= 18 and weight <= 70:
    print("You are a Smart Guy")
