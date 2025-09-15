############# Program 1 #############
# Determine if a given string is empty
program1Num = input("Write something: ")
if program1Num == "":
    print("String is empty")
else:
    print("String is not empty")


# ############# Program 2 #############
# Count the number of vowels in a string
program2String = str(input("Write something: "))
vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
vowelCount = 0
for i in range(0, len(vowels)):
    if program2String == vowels[i]:
        vowelCount += 1
    elif program2String != vowels[i]:
        continue
    else:
        print("Please write alphabets")
print(vowelCount)


# ############# Program 3 #############
# Replace all occurrences of a given character in a string with another character

word = str(input("Write something: "))
wordToReplace = str(input("Enter character to replace: "))
wordToReplaceWith = str(input("Enter character to replace with: "))

newString = ""

for i in range(0, len(word)):
    if word[i] == wordToReplace:
        newString += wordToReplaceWith
    elif word[i] != wordToReplace:
        newString += word[i]
    else:
        print("Invalid entries")
print(newString)


# ############# Program 4 #############
# Extract the domain name from a URL string
urlString = str(input("Enter URL: "))
urlDomain = ""

for i in range(8, len(urlString)):
    if urlString[i] == "/":
        break
    elif urlString[i] != "/":
        urlDomain += urlString[i]
    else:
        print("Invalid URL")


print(urlDomain)
