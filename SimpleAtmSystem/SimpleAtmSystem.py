balance = 5000
pin = 1234
entered_pin = 1234

if entered_pin == pin:
    print("Welcome to ATM")
    
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = 1

    if choice == 1:
        print("Your Balance is:", balance)

    elif choice == 2:
        deposit = 2000
        balance = balance + deposit
        print("Deposited:", deposit)
        print("New Balance:", balance)

    elif choice == 3:
        withdraw = 1500
        if withdraw <= balance:
            balance = balance - withdraw
            print("Withdrawn:", withdraw)
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance")

    elif choice == 4:
        print("Thank you for using ATM")

    else:
        print("Invalid Choice")

else:
    print("Incorrect PIN")
