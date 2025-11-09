balance = 0
is_running = True


def show_balance(balance):
    print(f"You have a balance of {balance:.2f}")


def deposit():
    global balance
    depo_amount = float(input("Please enter a amount to deposit"))
    if depo_amount <= 0:
        print("amount not valid!")
    else:
        balance += depo_amount
        print("balance deposited successfully!")


def withdraw():
    global balance
    withdraw_amount = float(input("Please enter a amount to withdraw"))
    if withdraw_amount <= 0 or withdraw_amount > balance:
        print("amount not valid or exceeds !")
    else:
        balance -= withdraw_amount
        print("Withdraw succuess!")


while is_running:
    print("**********************")
    print("Welcome to our bank")
    print("**********************")
    print("**********************")
    print("1:Show balance")
    print("2:Deposit amoutn")
    print("3:WithDraw amount")
    print("4:Exit")
    print("**********************")

    choice = int(input("Enter your choice(1-4): "))

    if choice == 1:
        show_balance(balance)
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice == 4:
        is_running = False
    else:
        print("Please enter the valid choice")

print("Thank for using our service! Have a good day ")
