Balance = 10000
while True:
    print("Welcome to the ATM Simulation")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Please select an option (1-4): ")

    if choice == '1':
        print(f"Your current balance is: ${Balance}")
    elif choice == '2':
        deposit_amount = float(input("Enter the amount to deposit: "))
        Balance += deposit_amount
        print(f"${deposit_amount} has been deposited. New balance is: ${Balance}")
    elif choice == '3':
        withdraw_amount = float(input("Enter the amount to withdraw: "))
        if withdraw_amount > Balance:
            print("Insufficient funds.")
        else:
            Balance -= withdraw_amount
            print(f"${withdraw_amount} has been withdrawn. New balance is: ${Balance}")
    elif choice == '4':
        print("Thank you for using the ATM Simulation. Goodbye!")
        break
    else:
        print("Invalid option selected. Please try again.")