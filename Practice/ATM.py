userName = input("Enter your name: ")
pin = input("Enter your PIN: ")
balance = 500


print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")

choice = input("")

if choice == "1":
    (f"{userName.capitalize}! Your balance is {balance}")
elif choice == "2":
    deposit = int(input("Enter amount to deposit: "))
    balance += deposit
    print(f"Amount deposited successfully! Your new balance is {balance}")
elif choice == "3":
    amount = int(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        print(f"Amount withdrawn successfully! Your new balance is {balance}")
elif choice == "4":
    print("Thank you for using our ATM!")