####################### Second Assignment #######################

##### Even or Odd Counter in a Range #####
range1 = int(input("Enter range starting point: "))
range2 = int(input("Enter range ending point: "))

even = 0
odd = 0

repeat = True


for i in range(range1, range2 + 1):
    if i % 2 == 0:
        even += 1
        print(f"{i} is even")
    else:
        odd += 1
        print(f"{i} is odd")

print(f"Total even numbers: {even}")
print(f"Total odd numbers: {odd}")

print("Type '1' to repeat the program")
print("Type '2' to exit the program")

repeatChoice = input("Enter your choice: ")

if repeatChoice == "1":
    even = 0
    odd = 0
    for i in range(range1, range2 + 1):
        if i % 2 == 0:
            even += 1
            print(f"{i} is even")
        else:
            odd += 1
            print(f"{i} is odd")

    print(f"Total even numbers: {even}")
    print(f"Total odd numbers: {odd}")

else:
    print("Program Completed")
