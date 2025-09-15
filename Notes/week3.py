###################### Tuple ######################
tuple = ("Pakistan", "India", "Bangladesh", "Sri Lanka", "Nepal")

### Accessing tuple elements
print(tuple[2])  # Accessing the third element

### Membership test
if "India" in tuple:
    print("India is in the tuple")
print("Pakistan" in tuple)  # Checking if "Pakistan" is in the tuple
print("Pakistan" not in tuple)  # Checking if "Pakistan" is not in the tuple

### Unpacking tuple
var1, var2, var3, var4, var5 = tuple
print(var1)  # Output: Pakistan

### Counting and finding index
tuple.count("India")  # Count occurrences of "India"
tuple.index("Bangladesh")  # Find index of "Bangladesh"


###################### Functions ######################


def greet(name):
    """Function to greet a user."""
    print(f"Hello, {name}!")


greet("Bashaar")  # Calling the function with an argument


def add_numbers(num1, num2):
    c = num1 + num2
    return c


add_numbers(5, 10)  # Calling the function with two arguments
add_numbers(num2=20, num1=10)  # Calling the function with keyword arguments


###################### Built-In Functions ######################

num1 = 32
num2 = 64

### Finding Biggest Number
print(max(num1, num2))  # Output: 64

### Finding Smallest Number
print(min(num1, num2))  # Output: 32

### Adding Numbers
print(sum([num1, num2]))  # Output: 96


###################### Sets ######################
set1 = {"Bashaar", 1, "Bashaar", 1.5}
print(set1[0])  # Error

### Adding elements to a set
set1.add("New Element")

### Removing elements from a set
set1.remove("Bashaar")  # Removes "Bashaar" from the set

### Joining sets
set2 = {2, 3, 4}
set3 = set1.union(set2)  # Joins set1 and set2

########## Methods
### Intersection
set4 = {1, 2, 3}
set2.intersection_update(set3)  # Show only similar values between set2 and set3

### Difference
# Remove all elements that are similar in set4 from set3 and stores set3 remaining vaules into set5
set5 = set3.difference(set4) 

### Symmetric Difference
# Show all elements that are not similar in set4 and set3
set5 = set3.symmetric_difference(set4) 

### Copying a set
set6 = set3.copy()  # Creates a copy of set3

### Discard a set
set3.discard("")  # Removes 2 from set3 if it exists, does nothing if it doesn't