# Create the variables
bill_total = float(input('Enter total paid: '))
tip_percentage = int(input('Enter tip percentage: '))
number_of_people = int(input('Enter number of people: '))

# calculate the tip, final total and how much each person pays
tip = bill_total * (tip_percentage / 100)
total = tip + bill_total
total_to_pay = total / number_of_people

# Show how much each person will pay:
print(f'Each person will pay: {total_to_pay:.2f}')
