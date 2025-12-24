# ATM PIN Verification Mini Project

correct_pin = "1234"
attempts = 3
balance = 5000

while attempts > 0:
    pin = input("Enter your ATM PIN: ")

    if pin == correct_pin:
        print("\nPIN verified successfully!")
        
        while True:
            print("\n--- ATM MENU ---")
            print("1. Check Balance")
            print("2. Withdraw Money")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                print(f"Your balance is ₹{balance}")

            elif choice == "2":
                amount = int(input("Enter amount to withdraw: "))
                if amount <= balance:
                    balance -= amount
                    print(f"₹{amount} withdrawn successfully.")
                else:
                    print("Insufficient balance.")

            elif choice == "3":
                print("Thank you for using the ATM.")
                break

            else:
                print("Invalid option. Try again.")
        break

    else:
        attempts -= 1
        print(f"Incorrect PIN. Attempts left: {attempts}")

        if attempts == 0:
            print("Card blocked. Too many wrong attempts.")
