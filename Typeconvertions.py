# list to tuple
my_list = (1,2,3,4)
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple)) #output:(1,2,3,4)

# tuple to list
my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)
print(tuple(my_list)) #output:[5,6,7]

# list to set 
my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set)) #output:{1,2,3,4}

# set to list
my_set = {10,20,30}
my_list = list(my_set)
print(my_list)
print(type(my_list)) #output:[10,20,30]

# dictionary to list of keys
student = {'name': 'john', 'age': 20, 'grade': 'A'}
key_list = list(student.keys())
print(key_list) #output:['name', 'age','grade']

# dictionary to list of values
student = {'name': 'john', 'age':20, 'grade':'A'}
values_list = list(student.values())
print(values_list) #output:['john',20,'A']

# dictionary to list of items
student = {'name': 'john', 'age':20}
items_list = list(student.items())
print(items_list) #output:[('name', 'john') ('age',20)]

               

