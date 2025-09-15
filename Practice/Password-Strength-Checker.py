password = input("Enter your password: ")

strength = 0

for i in range(0, len(password)):
    if (
        password[i] == "*"
        or password[i] == "/" or password[i] == "-" or password[i] == "'" or password[i] == '"' or password[i] == "`"
        or password[i] == "!" or password[i] == "@" or password[i] == "#" or password[i] == "$" or password[i] == "%"
        or password[i] == "^" or password[i] == "&" or password[i] == "<" or password[i] == ">" or password[i] == "~"
        or password[i] == "|" or password[i] == "?" or password[i] == ":" or password[i] == ";" or password[i] == "."
        or password[i] == "," or password[i] == "+" or password[i] == "_"
    ):
        strength += 5

    if (
        password[i] == "1"
        or password[i] == "2"
        or password[i] == "3"
        or password[i] == "4"
        or password[i] == "5"
        or password[i] == "6"
        or password[i] == "7"
        or password[i] == "8"
        or password[i] == "9"
        or password[i] == "0"
    ):
        strength += 3

    if password[i] == "\u00a0":
        strength -= 100


if len(password) >= 8:
    strength += 2


if strength < 0:
    print("Can't add spaces in password.")
elif strength < 2:
    print("Password is so weak.")
elif strength >= 2 and strength <= 5:
    print("Password is not strong.")
elif strength > 5 and strength <= 10:
    print("Password is still not strong.")
elif strength > 10 and strength <= 15:
    print("Password is strong.")
else:
    print("Password is strong.")