num = int(input("Enter the number you want table of: "))
limit = int(input("Enter where till you want table: "))

table = ""

for i in range(0, limit + 1):
    table += f"{num} X {i} = {num*i}\n"
print(table)
