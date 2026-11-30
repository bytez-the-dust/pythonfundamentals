billTotal = float(input("Please input your total bill: "))

while billTotal <= 0:
    print("You did not input a value for bill total")
    billTotal = float(input("Please input it: "))

tipPercent = float(input("Please input the tip percentage (just number): "))

while tipPercent <= 0:
    print("You did not input a value for tip percentage")
    tipPercent = float(input("Please input it: "))

numPeople = int(input("Please input the total number of people: "))

while numPeople <= 0:
    print("The number of people must be greater than zero.")
    numPeople = int(input("Please input a valid number: "))

tipValue = billTotal * (tipPercent / 100)
total = billTotal + tipValue

print(f"Tip: {tipValue}")
print(f"Total with tip: {total}")
print(f"Each person pays: {total / numPeople}")
