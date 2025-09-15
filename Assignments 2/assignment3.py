############# Program 1 #############
# Check which number is greater between two numbers
program1Num1 = int(input("Enter first number: "))
program1Num2 = int(input("Enter second number: "))
if program1Num1 > program1Num2:
    print("First number is greater than second number")
elif program1Num1 < program1Num2:
    print("Second number is greater than second number")
elif program1Num1 == program1Num2:
    print("Both numbers are equal")
else:
    print("Please enter a valid number")


############# Program 2 #############
# Check which number is greater between three numbers
program2Num1 = int(input("Enter first number: "))
program2Num2 = int(input("Enter second number: "))
program2Num3 = int(input("Enter third number: "))
if program2Num1 > program2Num2 and program2Num1 > program2Num3:
    print("First number is greater than both numbers")
elif program2Num2 > program2Num1 and program2Num2 > program2Num3:
    print("Second number is greater than both numbers")
elif program2Num3 > program2Num1 and program2Num3 > program2Num2:
    print("Third number is greater than both numbers")
elif program2Num3 == program2Num1 and program2Num3 == program2Num2:
    print("All numbers are equal")
else:
    print("Please enter a valid number")


############# Program 3 #############
# Check if number positive or negative
program3Num = int(input("Enter number: "))
if program3Num > 0:
    print("Number is positive")
elif program3Num < 0:
    print("Number is negative")
elif program3Num == 0:
    print("Number is 0")
else:
    print("Please enter a valid number")


############# Program 4 #############
# Check if number is divisible by 5 or 11
program4Num = int(input("Enter number: "))
if program4Num % 5 == 0:
    print("Number is divisible by 5")
elif program4Num % 11 == 0:
    print("Number is divisible by 11")
elif program4Num % 5 != 0 and program4Num % 11 != 0:
    print("Number is not divisible by 5 or 11")
else:
    print("Please enter a valid number")


############# Program 5 #############
# Check number is even or add
program5Num = int(input("Enter number: "))
if program5Num % 2 == 0:
    print("Number is even")
elif program5Num % 2 != 0:
    print("Number is odd")
else:
    print("Please enter a valid number")


############# Program 6 #############
# Check if the year is e leap year or not
problem6Num = int(input("Enter any Year: "))

if problem6Num % 4 == 0:
    print("Year is Leap Year.")
else:
    print("Year is not Leap Year.")


############# Program 7 #############
# Check if the alphabet is vowel or consonant
alphabet = str(input("Enter alphabet: "))

if (
    alphabet == "A"
    or alphabet == "a"
    or alphabet == "E"
    or alphabet == "e"
    or alphabet == "I"
    or alphabet == "i"
    or alphabet == "O"
    or alphabet == "o"
    or alphabet == "U"
    or alphabet == "u"
):
    print("Alphabet is Vowel")
else:
    print("Alphabet is Consonant")


############# Program 8 #############
# Check if the alphabet is uppercase or lowercase
program8alphabet = str(input("Enter alphabet: "))

if program8alphabet >= "A" and program8alphabet <= "Z":
    print("Alphabet is Uppercase")
elif program8alphabet >= "a" and program8alphabet <= "z":
    print("Alphabet is Lowercase")
else:
    print("Please enter a valid alphabet")


############# Program 9 #############
# Ask a number from user and print which day comes in that place
program9Num = int(input("Enter a number from 1-7: "))

if program9Num == 1:
    print("Monday")
elif program9Num == 2:
    print("Tuesday")
elif program9Num == 3:
    print("Wednesday")
elif program9Num == 4:
    print("Thursday")
elif program9Num == 5:
    print("Friday")
elif program9Num == 6:
    print("Saturday")
elif program9Num == 7:
    print("Sunday")
else:
    print("Please enter a valid number from 1-7")


############# Program 10 #############
# Ask a number from user and print which month comes in that place and how many days it have
program10Num = int(input("Enter a number from 1-12: "))

if program10Num == 1:
    print("January has 31 Days")
elif program10Num == 2:
    print("February has 28 (29 if leap year) Days")
elif program10Num == 3:
    print("March has 31 Days")
elif program10Num == 4:
    print("April has 30 Days")
elif program10Num == 5:
    print("May has 31 Days")
elif program10Num == 6:
    print("June has 30 Days")
elif program10Num == 7:
    print("July has 31 Days")
elif program10Num == 8:
    print("August has 31 Days")
elif program10Num == 9:
    print("September has 30 Days")
elif program10Num == 10:
    print("October has 31 Days")
elif program10Num == 11:
    print("November has 30 Days")
elif program10Num == 12:
    print("December has 31 Days")
else:
    print("Please enter a valid number from 1-12")


############# Program 11 #############
# Write a program to input marks of five subjects Physics, Chemistry, Biology, Mathematics and Computer. Calculate percentage and grade according to following:
# Percentage >= 90% : Grade A
# Percentage >= 80% : Grade B
# Percentage >= 70% : Grade C
# Percentage >= 60% : Grade D
# Percentage >= 40% : Grade E
# Percentage < 40% : Grade F
percentage = int(input("Enter your marks: "))

if percentage >= 90:
    print("Your Grade is A")
elif percentage >= 80:
    print("Your Grade is B")
elif percentage >= 70:
    print("Your Grade is C")
elif percentage >= 60:
    print("Your Grade is D")
elif percentage >= 40:
    print("Your Grade is E")
elif percentage < 40:
    print("Your Grade is F")
else:
    print("Number is out of Range.")


############# Program 12 #############
# Write a program to input basic salary of an employee and calculate gross salary according to following:
# Basic Salary <= 10000 : HRA=20%, DA=80%
# Basic Salary <=20000 : HRA=25%, DA=90%
# Basic Salary> 20000 : HRA = 30%, DA = 95%
salary = int(input("Enter your salary: "))

if salary <= 10000:
    hra = (20 / 100) * salary
    da = (80 / 100) * salary
    grossSalary = salary + hra + da
    print("Your Gross Salary is", int(grossSalary))
elif salary <= 20000:
    hra = (25 / 100) * salary
    da = (90 / 100) * salary
    grossSalary = salary + hra + da
    print("Your Gross Salary is", int(grossSalary))
elif salary > 20000:
    hra = (30 / 100) * salary
    da = (95 / 100) * salary
    grossSalary = salary + hra + da
    print("Your Gross Salary is", int(grossSalary))
else:
    print("Number is out of Range.")


############# Program 13 #############
# Write a program to input electricity unit charges and calculate total electricity bill according to following:
# For first 50 units Rs. 0.50/unit
# For next 100 units Rs. 0.75/unit
# For next 100 units Rs. 1.20/unit
# For units above 250 Rs. 1.50/unit
# An additional surcharge of 20% is added to the bill
units = int(input("Enter your elecricity units: "))
surcharge = (20 / 100) * units
unit = 0.50
bill = 0

if units <= 50:
    unit = 0.50
    bill = (unit * units) + surcharge
    print(f"Your Electricity Bill is Rs/{bill}")
elif units >= 50 and units <= 100:
    unit = 0.75
    bill = (unit * units) + surcharge
    print(f"Your Electricity Bill is Rs/{bill}")
elif units >= 100 and units <= 200:
    unit = 1.20
    bill = (unit * units) + surcharge
    print(f"Your Electricity Bill is Rs/{bill}")
elif units > 250:
    unit = 1.50
    bill = (unit * units) + surcharge
    print(f"Your Electricity Bill is Rs/{bill}")
else:
    print("Please enter a valid number")
