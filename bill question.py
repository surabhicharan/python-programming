units = int(input("enter the units"))
if units is 1-100:
    bill = units * 5
elif units is 101-200:
    bill = (100 * 5) + (100-units * 7) 
elif units is 201-1000000:
    amount = (100 * 5) + (100 * 7) + (200-units * 10)
print("total electricity bill amount = $", amount)   