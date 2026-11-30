bill= float(input("tell me the bill:"))
tip=int(input("tell me the tip: "))
people=int(input("tell me the number of people:"))

tip_total = bill * (tip / 100)
total= (tip_total + bill)
total_per_people = float(total / people)
print(f"each person have to pay: {total_per_people}")