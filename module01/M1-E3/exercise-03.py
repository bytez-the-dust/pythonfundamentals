bill = float(input('Enter the bill'))
tip = int(input("Enter the tip percentage"))
people = int(input("enter number of people"))


total_tip = (tip * bill / 100)
final_tip = ( bill + total_tip)
people_money = (final_tip / people)

print (total_tip)
print (final_tip)
print (people_money)