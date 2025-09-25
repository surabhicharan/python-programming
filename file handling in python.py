#writing data to a file
#write()
f=open("data.txt", "w")
f.write ("hello,world \n")
f.close

#write lines()
f=open("data.txt","w")
f.writelines(["Line1\n","Line2\n","Line3\n"])
f.close

#reading data from a file
#read()
f=open("data.txt","r")
print(f.read (0)) #reads entire file
print(f.read(4))  #reads first 5 characters
f.close

#readline()
f=open("data.txt","r")
print(f.readline(0)) #first line
print(f.readline(0)) #second line
f.close  

#readline()
f=open("data.txt","r")
lines = f.readlines()
print(lines) # line ["Line1\n","Line2\n","Line3\n"]
f.close
  
#random access file operations
f=open("data.txt","r")
print(f.read(4))   #reading first 4 characters
print("pointer at:", f.tell())  #shows position
f.seek(0) #moves pointer to begining
print(f.read(4))    #reads again from start






