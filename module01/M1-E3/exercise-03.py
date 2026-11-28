bill_total = float(input("Enter the total bill amount: "))
tip_percentage = int(input("Enter the tip percentage (as a whole number): "))
tip_amount = bill_total * (tip_percentage / 100)
total_amount = bill_total + tip_amount
print(f"Tip amount: ${tip_amount:.2f}")
print(f"Total amount to be paid: ${total_amount:.2f}")
