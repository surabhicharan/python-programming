import array
num=array.array('i',[10,20,30,40,50])
#1
print(num[0])
print(num[-1])
#2
print(num[2:5])
#3
print(num[-3])
#4
print(num[::2])
#5
import array
arr=array.array('i',[10,20,30,40,50])
slice_arr=arr[:4]
#calculating sum using a loop
total=0
for num in slice_arr:
    total+=num
print("sliced array:",slice_arr)
print("sum",total)        
#6
import array
num=array.array('i',[10,20,30,40,50])
print(num[::-1])
