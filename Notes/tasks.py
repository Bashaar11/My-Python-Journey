################ Shop Inventory Management ################
inventory = [
    ("Notebook", 50),
    ("Pen", 200),
    ("Eraser", 150),
    ("Pencil", 100),
    ("Marker", 75),
    ("Stapler", 30),
    ("Tape", 60),
    ("Glue", 40),
    ("Scissors", 25),
    ("Paper Clips", 500),
    ("Folders", 80),
    ("Highlighters", 90),
    ("Ruler", 45),
    ("Whiteboard Marker", 35),
    ("Sticky Notes", 120),
]

expensive_items = []

cheap_items = 0

for i in range(0, len(inventory)):
    if inventory[i][1] < 50:
        cheap_items += 1
    elif inventory[i][1] >= 50:
        expensive_items.append(inventory[i][0])

print("Expensive items: ", expensive_items)
print("Number of cheap items: ", cheap_items)


################ Temperature Checker ################
cities = [
    ("Karachi", 40),
    ("Lahore", 30),
    ("Islamabad", 25),
    ("Peshawar", 28),
    ("Quetta", 20),
    ("Multan", 32),
    ("Faisalabad", 29),
    ("Hyderabad", 33),
    ("Gujranwala", 31),
    ("Sialkot", 27),
]

userCity = input("Enter the name of the city: ")

for i in range(0, len(cities)):
    if cities[i][0].lower() == userCity:
        print(f"The temperature in {userCity.capitalize()} is {cities[i][1]}°C")
        break
    else:
        print("City not found in the list.")
        break

################ Login Form ################
userData = [
    ("Bashaar", "1bashaar1"),
    ("Ali", "ali123"),
    ("Sara", "sara456"),
    ("Ahmed", "ahmed789"),
    ("Fatima", "fatima101"),
    ("Zain", "zain202"),
    ("Aisha", "aisha303"),
    ("Omar", "omar404"),
    ("Hina", "hina505"),
    ("Bilal", "bilal606"),
]

username = input("Enter your username: ")
password = input("Enter your password: ")

for i in range(0, len(userData)):
    if userData[i][0] == username.capitalize() and userData[i][1] == password:
        print("Login successful!")
        break
    else:
        print("Invalid username or password. Please try again.")
        break
