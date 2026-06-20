balance = 5000
correct_pin = "1234"


def check_balance():
    print("Your Balance =", balance)


def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print("Deposit successful")
    print("New Balance =", balance)


def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))

    if amount > balance:
        print("Insufficient Balance")
    else:
        balance -= amount
        print("Withdrawal successful")
        print("Remaining Balance =", balance)


print("Welcome to ATM")

pin = input("Enter PIN: ")

if pin == correct_pin:
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you")
            break
        else:
            print("Invalid Option")

else:
    print("Wrong PIN")