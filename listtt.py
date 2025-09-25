numbers =[5,10,15,20,25]
print(numbers)


#adding an element
numbers.append(38)
print(numbers)


#removing an element
numbers.remove(15)
print(numbers)

#changing an element
numbers[2]=18
print(numbers)

#accessing an element
print(numbers[3])
print(numbers[-1])

#sort the list
numbers.sort()
print(numbers)


days=input("enter the day:") 
if days in ["sunday","monday","tuesday","wednesday"]:
    print("it is in a list")
else:
    print("it is not in a list")
        