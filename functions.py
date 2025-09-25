#passing parameters and arguments
def greet_user(name):
    print("Hello",name)
#calling function with argumentys
greet_user("teja")       #output=Hello,teja


#functions arguments types
# a, positional arguments
def add (a,b):
    print("sum is:", a+b)
add(5,10)               #output : sum is 15


#keywords arguments
def introduce (name,age):
    print(f"my name is {name} and iam {age} years old")
introduce (age=29, name="teja")
     
# b,default arguments
def greet (name="guest"):
    print("Hello",name)
greet()                 #output:Hello,guest
greet("teja")           #output:Hello,teja

   
   