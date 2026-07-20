try:
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Amount must be greater than zero.")
    else:
        print("Please collect your cash.")

except ValueError:
    print("Invalid amount entered.")

finally:
    print("Thank you for using our ATM.")