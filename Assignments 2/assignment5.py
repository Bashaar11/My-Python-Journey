array = [2, 23, 43, 234, 54, 234, 12, 65, 56, 2]

############# Program 1 #############
# Print numbers from 1-10
for i in range(1, 10 + 1):
    print(i)


# ############# Program 2 #############
# Print even numbers in given array
for i in range(0, len(array)):
    if array[i] % 2 == 0:
        print(array[i])


############# Program 3 #############
# Delete all occurrence of element in given array.
# program3Num = int(input("Enter the number you want to delete: "))
# for i in range(0, len(array)):
#     if array[i] == program3Num:
#         array.remove[""]


############# Program 4 #############
# Find the power of a number using for loop.
# program4Num1 = int(input("Enter the number you want power of: "))
# program4Num2 = int(input("Enter power of number: "))
# ans = 0
# for i in range(1, program4Num2):
#     ans += program4Num1 * program4Num1
# print(ans, "This program is under process")


############# Program 5 #############
# Print this pattern using for loop.
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# 1 2 3 4 5 6
# 1 2 3 4 5 6 7
# 1 2 3 4 5 6 7 8

pattern = ""

for i in range(1, 8 + 1):
    for j in range(1, i + 1):
        pattern += f"{str(j)} "
        print(pattern)
    pattern += "\n"


############# Program 6 #############
# Find the no of digits in a number.
program6Num = input("Enter the number: ")
print(len(program6Num))


############# Program 7 #############
# Find the largest number in array.
maximum = array[0]

for i in range(0, len(array)):
    if array[i] > maximum:
        maximum = array[i]
print(maximum)


############# Program 8 #############
# Linear search algorithm.
program8Num = int(input("Enter the number you want to search: "))

for i in range(0, len(array)):
    if program8Num == array[i]:
        print(f"The given number is at index of {i}")
        break
    elif program8Num != array[i]:
        continue
    else:
        print("Please enter a valid number")
