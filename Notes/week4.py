###################### Diciotaries ######################
dict1 = {
    1: "Ali",
    "age": [21, "Twenty One"],
    "country": "Paskitan",
    "city": "Faisalabad",
}

print(dict1["age"])  # Output: [21, "Twenty One"]

### Changing Value
dict1["age"] = 22
dict1["area"] = "Wapda City"

### Finding Value
# This will check if the key exists in the dictionary
print("country" in dict1)  # Output: True
print("Pakistan" in dict1)  # Output: False

# This will check if the value exists in the dictionary
print("Pakistan" in dict1.values())  # Output: True

# This will get the value from the dictionary
print(dict1.get("country"))  # Output: Paskitan


### Nested Dictionary
dict2 = {
    "name": "Ali",
    "age": 21,
    "address": {"country": "Pakistan", "city": "Faisalabad"},
    "hobbies": ["reading", "gaming", "coding"],
}


### Methods
# Clearing whole dictionary
dict2.clear()  # This will remove all items from the dictionary

# Getting keys
print(dict2.keys())  # Output: dict_keys(['name', 'age', 'address

# Getting values
# Output: dict_values(['Ali', 21, {'country': 'Pakistan', 'city': 'Faisalabad'}, ['reading', 'gaming', 'coding']])
print(dict2.values())

# Getting items
# Output: dict_items([('name', 'Ali'), ('age', 21), ('address', {'country': 'Pakistan', 'city': 'Faisalabad'}), ('hobbies', ['reading', 'gaming', 'coding'])])
print(dict2.items())

# Removing an item
dict2.pop("age")  # This will remove the key 'age' and its value
dict2.popitem()  # This will remove the last inserted item