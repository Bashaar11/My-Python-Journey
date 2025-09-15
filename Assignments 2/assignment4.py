print(
    "INITIAL CITIES\nFaisalabad    Lahore    Karachi    Islamabad    Burewala    Shiekhupura    Kashmir"
)
cities = [
    "Faisalabad",
    "Lahore",
    "Karachi",
    "Islamabad",
    "Burewala",
    "Shiekhupura",
    "Kashmir",
]
############# Program 1 #############
# Add user city in in cities
userCity = str(input("Add your city: "))
cities.append(userCity.title())
print(cities)
