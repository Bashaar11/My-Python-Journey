import math
from functools import reduce

############################# TESTS #############################
def gcd(a, b):
    """Calculate Greatest Common Divisor using Euclidean algorithm"""
    while b:
        a, b = b, a % b
    return a


def lcm_two_numbers(a, b):
    """Calculate LCM of two numbers using the formula: LCM(a,b) = |a*b| / GCD(a,b)"""
    return abs(a * b) // gcd(a, b)


def lcm_multiple_numbers(numbers):
    """Calculate LCM of multiple numbers"""
    return reduce(lcm_two_numbers, numbers)


def lcm_using_math_module(a, b):
    """Calculate LCM using Python's built-in math module (Python 3.9+)"""
    return abs(a * b) // math.gcd(a, b)


def get_valid_input():
    """Get valid integer input from user"""
    while True:
        try:
            value = int(input())
            if value < -99999999:
                print("Please enter a positive integer: ", end="")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a positive integer: ", end="")


############################# LCM AND FIRST STEPS OF SIMPLIFICATIONS #############################
def main():
    global last_main_result  # Declare global variable to share results
    global LCMmultipleNumbersChoice  # Declare global variable to share results

    while True:
        print("=== Step 1: Below Values LCM Calculator ===")
        print("Choose an option:")
        print("1. Simplification")
        print("2. LCM")
        print("3. Ratio or Proportion")
        print("4. Exit")
        choice = input("\nEnter your choice (1-4): ")
        
        ########## Simplification
        if choice == "1":
            print("=== Choose Operation ===")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            print("5. Convert Form")
            simplificationChoice = input("\nEnter your choice (1-4): ")
            
            ########## Addition Operation
            if simplificationChoice == "1":
                print("=== For How Many Values ===")
                LCMmultipleNumbersChoice = input("How many values in range of 2-5? ")

                if LCMmultipleNumbersChoice == "2":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()

                    lcmForAddition = lcm_two_numbers(belowNum1, belowNum2)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    
                    result = int(overNumChanged1) + int(overNumChanged2)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "3":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    
                    result = int(overNumChanged1) + int(overNumChanged2) + int(overNumChanged3)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "4":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()
                    
                    print("\nEnter fourth over number: ", end="")
                    overNum4 = get_valid_input()
                    print("Enter fourth below number: ", end="")
                    belowNum4 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3, belowNum4)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    overNumChanged4 = (lcmForAddition / belowNum4) * overNum4
                    
                    result = int(overNumChanged1) + int(overNumChanged2) + int(overNumChanged3) + int(overNumChanged4)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "5":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()
                    
                    print("\nEnter fourth over number: ", end="")
                    overNum4 = get_valid_input()
                    print("Enter fourth below number: ", end="")
                    belowNum4 = get_valid_input()
                    
                    print("\nEnter fifth over number: ", end="")
                    overNum5 = get_valid_input()
                    print("Enter fifth below number: ", end="")
                    belowNum5 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3, belowNum4, belowNum5)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    overNumChanged4 = (lcmForAddition / belowNum4) * overNum4
                    overNumChanged5 = (lcmForAddition / belowNum5) * overNum5
                    
                    result = int(overNumChanged1) + int(overNumChanged2) + int(overNumChanged3)
                    + int(overNumChanged4) + int(overNumChanged5)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                else:
                    print("Number is out of range")
            
            ########## Subtraction Operation
            if simplificationChoice == "1":
                print("=== For How Many Values ===")
                LCMmultipleNumbersChoice = input("How many values in range of 2-5? ")

                if LCMmultipleNumbersChoice == "2":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()

                    lcmForAddition = lcm_two_numbers(belowNum1, belowNum2)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    
                    result = int(overNumChanged1) - int(overNumChanged2)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "3":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    
                    result = int(overNumChanged1) - int(overNumChanged2) - int(overNumChanged3)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "4":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()
                    
                    print("\nEnter fourth over number: ", end="")
                    overNum4 = get_valid_input()
                    print("Enter fourth below number: ", end="")
                    belowNum4 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3, belowNum4)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    overNumChanged4 = (lcmForAddition / belowNum4) * overNum4
                    
                    result = int(overNumChanged1) - int(overNumChanged2) - int(overNumChanged3) - int(overNumChanged4)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                elif LCMmultipleNumbersChoice == "5":
                    print("\nEnter first over number: ", end="")
                    overNum1 = get_valid_input()
                    print("Enter first below number: ", end="")
                    belowNum1 = get_valid_input()
                    
                    print("\nEnter second over number: ", end="")
                    overNum2 = get_valid_input()
                    print("Enter second below number: ", end="")
                    belowNum2 = get_valid_input()
                    
                    print("\nEnter third over number: ", end="")
                    overNum3 = get_valid_input()
                    print("Enter third below number: ", end="")
                    belowNum3 = get_valid_input()
                    
                    print("\nEnter fourth over number: ", end="")
                    overNum4 = get_valid_input()
                    print("Enter fourth below number: ", end="")
                    belowNum4 = get_valid_input()
                    
                    print("\nEnter fifth over number: ", end="")
                    overNum5 = get_valid_input()
                    print("Enter fifth below number: ", end="")
                    belowNum5 = get_valid_input()

                    lcmForAddition = lcm_multiple_numbers(belowNum1, belowNum2, belowNum3, belowNum4, belowNum5)
                    defaultLCM = lcmForAddition
                    
                    overNumChanged1 = (lcmForAddition / belowNum1) * overNum1
                    overNumChanged2 = (lcmForAddition / belowNum2) * overNum2
                    overNumChanged3 = (lcmForAddition / belowNum3) * overNum3
                    overNumChanged4 = (lcmForAddition / belowNum4) * overNum4
                    overNumChanged5 = (lcmForAddition / belowNum5) * overNum5
                    
                    result = int(overNumChanged1) - int(overNumChanged2) - int(overNumChanged3)
                    - int(overNumChanged4) - int(overNumChanged5)
                    
                    print(f"{result}/{defaultLCM}")
                    break

                else:
                    print("Number is out of range")

            ########## Mulitply Operation
            elif simplificationChoice == "2":
                    print("=== For How Many Values ===")
                    multiplicationChoice = input("How many values in range of 2-5? ")
                    numbersToDivideWith = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                                        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                                        51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
                                        71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                                        91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
                    
                    primeNumbers = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
                    
                    ###### For two values
                    if multiplicationChoice == "2":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))

                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
                            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
            
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""First value after cutting is: {overNumbersForMultiply[0]}/{belowNumbersForMultiply[0]}
        Second value after cutting is: {overNumbersForMultiply[1]}/{belowNumbersForMultiply[1]}
        Final Result: {overValuesResult}/{belowValuesResult}""")                
                        break
                    
                    ###### For three values
                    elif multiplicationChoice == "3":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))

                        for i in range(0, 3):
                            for j in range(0, 3):
                                for k in range(0, 3):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                            
                        overValuesResult = (overNumbersForMultiply[0] * overNumbersForMultiply[1]
                                            * overNumbersForMultiply[2])
                        belowValuesResult = (belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                                            * belowNumbersForMultiply[2])
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
                            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
            
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""First value after cutting is: {overNumbersForMultiply[0]}/{belowNumbersForMultiply[0]}
        Second value after cutting is: {overNumbersForMultiply[1]}/{belowNumbersForMultiply[1]}
        Third value after cutting is: {overNumbersForMultiply[2]}/{belowNumbersForMultiply[2]}
        Final Result: {overValuesResult}/{belowValuesResult}""")                
                        break

                    ###### For four values
                    elif multiplicationChoice == "4":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))
                        
                        print("\nEnter fourth value over number: ", end="")
                        numberForMultiplyOver4 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver4))
                        print("Enter fourth value below number: ", end="")
                        numberForMultiplyBelow4 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow4))

                        for i in range(0, 4):
                            for j in range(0, 4):
                                for k in range(0, 4):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                            
                        overValuesResult = (overNumbersForMultiply[0] * overNumbersForMultiply[1]
                                            * overNumbersForMultiply[2] * overNumbersForMultiply[3])
                        belowValuesResult = (belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                                            * belowNumbersForMultiply[2] * belowNumbersForMultiply[3])
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
                            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
            
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""First value after cutting is: {overNumbersForMultiply[0]}/{belowNumbersForMultiply[0]}
        Second value after cutting is: {overNumbersForMultiply[1]}/{belowNumbersForMultiply[1]}
        Third value after cutting is: {overNumbersForMultiply[2]}/{belowNumbersForMultiply[2]}
        Fourth value after cutting is: {overNumbersForMultiply[3]}/{belowNumbersForMultiply[3]}
        Final Result: {overValuesResult}/{belowValuesResult}""")
                        break

                    ###### For five values
                    elif multiplicationChoice == "5":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))
                        
                        print("\nEnter fourth value over number: ", end="")
                        numberForMultiplyOver4 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver4))
                        print("Enter fourth value below number: ", end="")
                        numberForMultiplyBelow4 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow4))
                        
                        print("\nEnter fifth value over number: ", end="")
                        numberForMultiplyOver4 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver4))
                        print("Enter fifth value below number: ", end="")
                        numberForMultiplyBelow4 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow4))

                        for i in range(0, 4):
                            for j in range(0, 4):
                                for k in range(0, 4):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue               
                        
                            
                        overValuesResult = (overNumbersForMultiply[0] * overNumbersForMultiply[1] *
                                            overNumbersForMultiply[2] * overNumbersForMultiply[3] * overNumbersForMultiply[4])
                        belowValuesResult = (belowNumbersForMultiply[0] * belowNumbersForMultiply[1] *
                                            belowNumbersForMultiply[2] * belowNumbersForMultiply[3] * belowNumbersForMultiply[4])
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
                            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
            
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""First value after cutting is: {overNumbersForMultiply[0]}/{belowNumbersForMultiply[0]}
        Second value after cutting is: {overNumbersForMultiply[1]}/{belowNumbersForMultiply[1]}
        Third value after cutting is: {overNumbersForMultiply[2]}/{belowNumbersForMultiply[2]}
        Fourth value after cutting is: {overNumbersForMultiply[3]}/{belowNumbersForMultiply[3]}
        Fifth value after cutting is: {overNumbersForMultiply[3]}/{belowNumbersForMultiply[3]}
        Final Result: {overValuesResult}/{belowValuesResult}""")
                        break

                    else:
                        print("Number is out of range")

            ########## Divide Operation
            elif simplificationChoice == "3":
                    print("=== For How Many Values ===")
                    multiplicationChoice = input("How many values in range of 2-5? ")
                    numbersToDivideWith = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                                        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                                        51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
                                        71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                                        91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
                    
                    primeNumbers = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
                    
                    ###### For two values
                    if multiplicationChoice == "2":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))

                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {belowValuesResult}/{overValuesResult}""")                
                        break
                    
                    ###### For three values
                    elif multiplicationChoice == "3":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))

                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                        
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver3]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow3]
                        
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                        
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {belowValuesResult}/{overValuesResult}""")                
                        break

                    ###### For four values
                    elif multiplicationChoice == "4":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))
                        
                        print("\nEnter fourth value over number: ", end="")
                        numberForMultiplyOver4 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver4))
                        print("Enter fourth value below number: ", end="")
                        numberForMultiplyBelow4 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow4))

                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                        
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver3 , numberForMultiplyOver4]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow3, numberForMultiplyBelow4]
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver4]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow4]
                        
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                        
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {belowValuesResult}/{overValuesResult}""")                
                        break

                    ###### For five values
                    elif multiplicationChoice == "5":
                        overNumbersForMultiply = []
                        belowNumbersForMultiply = []
                        print("\nEnter first value over number: ", end="")
                        numberForMultiplyBelow1 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow1))
                        print("Enter first value below number: ", end="")
                        numberForMultiplyOver1 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver1))

                        print("\nEnter second value over number: ", end="")
                        numberForMultiplyOver2 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver2))
                        print("Enter second value below number: ", end="")
                        numberForMultiplyBelow2 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow2))
                        
                        print("\nEnter third value over number: ", end="")
                        numberForMultiplyOver3 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver3))
                        print("Enter third value below number: ", end="")
                        numberForMultiplyBelow3 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow3))
                        
                        print("\nEnter fourth value over number: ", end="")
                        numberForMultiplyOver4 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver4))
                        print("Enter fourth value below number: ", end="")
                        numberForMultiplyBelow4 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow4))
                        
                        print("\nEnter fifth value over number: ", end="")
                        numberForMultiplyOver5 = get_valid_input()
                        overNumbersForMultiply.append(int(numberForMultiplyOver5))
                        print("Enter fifth value below number: ", end="")
                        numberForMultiplyBelow5 = get_valid_input()
                        belowNumbersForMultiply.append(int(numberForMultiplyBelow5))

                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                        
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver3 , numberForMultiplyOver4, 
                                                numberForMultiplyOver5]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow3, numberForMultiplyBelow4,
                                                numberForMultiplyBelow5]
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                            
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver4, numberForMultiplyOver5]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow4, numberForMultiplyBelow5]
                        
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                
                        
                                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        firstOverValuesResult = overValuesResult
                        firstBelowValuesResult = belowValuesResult
                        
                        overNumbersForMultiply = [firstOverValuesResult, numberForMultiplyOver5]
                        belowNumbersForMultiply = [ firstBelowValuesResult, numberForMultiplyBelow5]
                        
                        
                        for i in range(0, 2):
                            for j in range(0, 2):
                                for k in range(0, 2):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (belowNumbersForMultiply[j] == overNumbersForMultiply[k]):
                                                    belowNumbersForMultiply[j] = 1
                                                    overNumbersForMultiply[k] = 1
                                                    
                                            
                                            elif (belowNumbersForMultiply[j] != primeNumbers[m]):
                                        
                                                if (
                                                    belowNumbersForMultiply[j] % numbersToDivideWith[l] == 0
                                                    and overNumbersForMultiply[k] % numbersToDivideWith[l] == 0
                                                ):
                                                    belowNumbersForMultiply[j] = int(belowNumbersForMultiply[j]
                                                                                    / numbersToDivideWith[l])
                                                    overNumbersForMultiply[k] = int(overNumbersForMultiply[k]
                                                                                    / numbersToDivideWith[l])
                                                        
                                            elif (belowNumbersForMultiply[j] == primeNumbers[m]):
                                                continue
                                            
                
                        overValuesResult = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                        belowValuesResult = belowNumbersForMultiply[0] * belowNumbersForMultiply[1]
                        
                        if overValuesResult == belowValuesResult:
                            print(f"Final Result: {overValuesResult}")
            
                        elif belowValuesResult == 1:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {overValuesResult}""")
                            
                        elif overValuesResult != belowValuesResult:
                            print(f"""Over values after calculation are: {overNumbersForMultiply}
        Below values after calculation are: {belowNumbersForMultiply}
        Final Result: {belowValuesResult}/{overValuesResult}""")                
                        break

                    else:
                        print("Number is out of range")
            
                        ########## For Converting Over Values Form Form
                
            ########## Converting Form
            elif simplificationChoice == "4":
                    print("=== Choose Operation ===")
                    print("1. Improper Fraction to Proper Fraction")
                    print("2. Mixed Numbers to Improper Fraction")
                    print("3. Mixed Numbers to Proper Fraction")
                    convertChoice = input("\nEnter your choice (1-3): ")
                    
                    numbersToDivideWith = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                                        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                                        51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
                                        71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                                        91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
                    
                    primeNumbers = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
                    
                    if convertChoice == "1":
            
                        print("Enter over number: ")
                        formOverNum = get_valid_input()
                        print("Enter below number: ")
                        formBelowNum = get_valid_input()
                        
                        for i in range(0, 1):
                            for j in range(0, 1):
                                for k in range(0, 1):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (formBelowNum == formOverNum):
                                                    formBelowNum = 1
                                                    formOverNum = 1
                                                    
                                            
                                            elif (formBelowNum != primeNumbers[m]):
                                        
                                                if (
                                                    formBelowNum % numbersToDivideWith[l] == 0
                                                    and formOverNum % numbersToDivideWith[l] == 0
                                                ):
                                                    formBelowNum = int(formBelowNum
                                                                        / numbersToDivideWith[l])
                                                    formOverNum = int(formOverNum
                                                                        / numbersToDivideWith[l])
                                                        
                                            elif (formBelowNum == primeNumbers[m]):
                                                continue

                        if formBelowNum <= 1:
                            result = (f"{formOverNum}")
                        elif formBelowNum > 1:
                            result = (f"{formOverNum}/{formBelowNum}")

                        print(
                            f"\nGiven fraction in proper form is: {result}"
                        )
                        break
                    
                    elif convertChoice == "2":
                        print("Enter over number: ")
                        formOverNum = get_valid_input()
                        print("Enter below number: ")
                        formBelowNum = get_valid_input()
                        print("Enter side number: ")
                        formSideNum = get_valid_input()

                        result = (formBelowNum * formSideNum) + formOverNum

                        print(
                            f"\nGiven fraction in improper form is: {result}/{formBelowNum}"
                        )
                        break
                    
                    elif convertChoice == "3":
                        print("Enter over number: ")
                        formOverNum = get_valid_input()
                        print("Enter below number: ")
                        formBelowNum = get_valid_input()
                        print("Enter side number: ")
                        formSideNum = get_valid_input()

                        improperResult = (formBelowNum * formSideNum) + formOverNum
                        
                        formOverNum = improperResult
                        
                        for i in range(0, 1):
                            for j in range(0, 1):
                                for k in range(0, 1):
                                    for l in range(0, len(numbersToDivideWith)):
                                        for m in range(0, len(primeNumbers)):
                                            if (formBelowNum == formOverNum):
                                                    formBelowNum = 1
                                                    formOverNum = 1
                                                    
                                            
                                            elif (formBelowNum != primeNumbers[m]):
                                        
                                                if (
                                                    formBelowNum % numbersToDivideWith[l] == 0
                                                    and formOverNum % numbersToDivideWith[l] == 0
                                                ):
                                                    formBelowNum = int(formBelowNum
                                                                        / numbersToDivideWith[l])
                                                    formOverNum = int(formOverNum
                                                                        / numbersToDivideWith[l])
                                                        
                                            elif (formBelowNum == primeNumbers[m]):
                                                continue
                        
                        if formBelowNum <= 1:
                            result = (f"{formOverNum}")
                        elif formBelowNum > 1:
                            result = (f"{formOverNum}/{formBelowNum}")

                        print(
                            f"\nGiven fraction in proper form is: {result}"
                        )
                        break

        ########## Just For LCM
        elif choice == "2":
                print("\nHow many numbers? ", end="")
                count = get_valid_input()

                numbers = []
                for i in range(count):
                    print(f"Enter number {i+1}: ", end="")
                    numbers.append(get_valid_input())

                result = lcm_multiple_numbers(numbers)
                last_main_result = result  # Store result globally
                print(f"\nLCM of {numbers} is: {result}")
                break

        ########## Ratio and Proportion
        elif choice == "3":
            print("=== Choose Operation ===")
            print("1. Ratio")
            print("2. Proportion")
            rationChoice = input("\nEnter your choice (1 or 2): ")
            
            ########## Ratio
            if rationChoice == "1":
                numbersToDivideWith = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                                        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                                        51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
                                        71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                                        91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
                    
                primeNumbers = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
            
                print("Enter first value: ", end="")
                ratioNum1 = get_valid_input()
                print("Enter second value: ", end="")
                ratioNum2 = get_valid_input()
                        
                for i in range(0, 1):
                    for j in range(0, 1):
                        for k in range(0, 1):
                            for l in range(0, len(numbersToDivideWith)):
                                for m in range(0, len(primeNumbers)):
                                    if (ratioNum2 == ratioNum1):
                                        ratioNum2 = 1
                                        ratioNum1 = 1
                                                    
                                            
                                    elif (ratioNum2 != primeNumbers[m]):
                                        
                                        if (
                                            ratioNum2 % numbersToDivideWith[l] == 0
                                            and ratioNum1 % numbersToDivideWith[l] == 0
                                        ):
                                            ratioNum2 = int(ratioNum2
                                                                / numbersToDivideWith[l])
                                            ratioNum1 = int(ratioNum1
                                                                / numbersToDivideWith[l])
                                                        
                                        elif (ratioNum2 == primeNumbers[m]):
                                            continue

                if ratioNum2 <= 1:
                    result = (f"{ratioNum1}")
                elif ratioNum2 > 1:
                    result = (f"{ratioNum1} : {ratioNum2}")

                print(
                    f"\nRatio of given values is: {result}"
                    )
                break

            ########## Proportion
            elif rationChoice == "2":
                numbersToDivideWith = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                                        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                                        51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
                                        71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90,
                                        91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
                    
                primeNumbers = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
                
                overNumbersForMultiply = []
            
                print("Enter first value before proportion: ", end='')
                ratioNum1 = get_valid_input()
                print("Enter the number you want to find value of: ", end='')
                ratioNumUndefined = get_valid_input()
                
                print("\nEnter first value after proportion: ", end='')
                ratioNum3 = get_valid_input()
                overNumbersForMultiply.append(int(ratioNum3))
                print("Enter second value after proportion: ", end='')
                ratioNum4 = get_valid_input()
                overNumbersForMultiply.append(int(ratioNum4))
                
                for i in range(0, 2):
                    for l in range(0, len(numbersToDivideWith)):
                        for m in range(0, len(primeNumbers)):
                            if (ratioNum1 == overNumbersForMultiply[i]):
                                ratioNum1 = 1
                                overNumbersForMultiply[i] = 1
                                                
                                        
                            elif (ratioNum1 != primeNumbers[m]):
                                    
                                if (
                                    ratioNum1 % numbersToDivideWith[l] == 0
                                    and overNumbersForMultiply[i] % numbersToDivideWith[l] == 0
                                ):
                                    ratioNum1 = int(ratioNum1
                                                / numbersToDivideWith[l])
                                    overNumbersForMultiply[i] = int(overNumbersForMultiply[i]
                                                                / numbersToDivideWith[l])
                                                    
                            elif (ratioNum1 == primeNumbers[m]):
                                continue
                            
                result = overNumbersForMultiply[0] * overNumbersForMultiply[1]
                   
                
                print(f"{ratioNum1}x{ratioNumUndefined} = {ratioNum3}x{ratioNum4}")
                print(f"{ratioNumUndefined} = {ratioNum3}x{ratioNum4}/{ratioNum1}")
                print(f"{ratioNumUndefined} = { result}")
                break
            
            
            else:
                print("Please enter a valid number. 1: Ratio 2: Proportion")
        
        ########## For Exiting Program
        elif choice == "4":
            break

        else:
            print(
                "Invalid choice.\n1. For: Simplification\n2. For: LCM\n3. For: Ratio and Proportion\n4. For: Exit"
            )


# Example usage and testing
if __name__ == "__main__":
    # Run some tests first
    # print("Running tests...")

    # Test cases
    test_cases = [(12, 18, 36), (15, 25, 75), (7, 13, 91), (10, 15, 30), (4, 6, 12)]

    # print("Test Results:")
    for a, b, expected in test_cases:
        result = lcm_two_numbers(a, b)
        status = "✓" if result == expected else "✗"
        # print(f"{status} LCM({a}, {b}) = {result} (expected: {expected})")

    # Test multiple numbers
    test_multiple = [4, 6, 8]
    result_multiple = lcm_multiple_numbers(test_multiple)
    # print(f"✓ LCM({test_multiple}) = {result_multiple}")

    # print("\nAll tests passed!\n")

    # Start the interactive calculator
    main()

    print("=" * 50)
