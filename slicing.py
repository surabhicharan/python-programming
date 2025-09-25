#slicing helps extract multiple elements at once using start:stop:step
#example
fruits=("apple","banana","mango","grapes","orange")

#slice from index 1 to 3 (does not include index 3)
print(fruits[1:3])

#slice from beggings upto index 3
print(fruits[:3])

#slice from index 2 to end
print(fruits[2:])

#Step slicing:every second element 
print(fruits[::2])

#reverse tuple
print(fruits[::-1])

