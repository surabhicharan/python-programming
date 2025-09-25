import array
numbers=array.array('i',[1,2,3,4,5])
print(numbers) #output: array ('i',[1,2,3,4,5])

#create float array
import array 
floats=array.array('f',[1.1,2.2,3.3])
print(floats) #output:('f',[1.1000562,2.000005522,3.00065223])

#operations on array

#accessing elements (indexing)
import array
num=array.array('i',[10,20,30,40,50])
print(num[0])
print(num[2])
print(num[-1])


#slicing arrays
import array
num=array.array('i',[10,20,30,40,50])
print(num[1:4])
print(num[::-1])

#adding elements
import array
num=array.array('i',[1,2,3])
num.append(4)
print(num) 
 
#insert at specific index ---.insert(index,value)  
num.insert(1,10)
print(num)

#removing elements
num.remove(10)
print(num)

#remove element by index 
del num[0]
print(num)



#baic operations on arrays
import array
num=array.array('i',[55,66,8,3,9,14,52])
print(len(num))
print(sum(num))
print(max(num))
print(min(num))



