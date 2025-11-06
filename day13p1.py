"""i=1
while i<6:
    print(i)
    i+=1
    if i==3:
        continue
    print(i)
else:
        print(i,"i is no longer less than 6")"""
#python for loops
# looping through a string
for x in  "banana":
    print(x)

#the break state ment
fruits = ["apple","banna","cherry"]
for x in fruits:
    print(x)
    if x=="banna":
        break
# the continue statement
for x in fruits:
    if x=="banana":
        continue
    print(x)

"""the range fuction
to loop through set of a code a specified number of times , we can use range function """
for x in range(5,9):
    print(x)
# increament the sequence with 3  (*default is 1)
for x in range (2,30,4):
    print(x)

#else in for loop
for x in range (6):
    print(x)
else:
        print("finally finished")

for x in range(6):
    if x ==3:break
    print(x)
else:
    print("finally finished")

#nested loops
adj =["red","big","tasty"]
fruits =["apple","banana","cherry","strawberry","raspberry"]
for x in adj:
    for y in fruits:
        print(x,y)


# a function is a block of code which only runs when it is called
def my_function():
    print("hello from a function ")

my_function()
# Arguments
#example
def my_fu(fname):
    print(fname +" "+"cristiano")

my_fu("cr7")
my_fu("ronaldo")
my_fu("goat")



## number of arguments
def myf(fname,mname,lname):
    print(fname+" "+mname+" "+lname+".")

myf("Warren","Edward ","Buffett")
myf("George","Soros ","")

#Arbitary Arguments
def myf(*kids):
    print("the youngest child is "+kids[0])
myf("emil","tobias","linus")


##example of arbitary arrguments
def greet_people(*names):
    
    if names:
        for name in names:
            print("Assalamualikum,", name)
    else:
        print("No one to greet.")

# Examples of calling the function with varying numbers of arguments
greet_people("Alice")
greet_people("Bob", "Charlie", "David")
greet_people()


## keyword example 3
def my_f(child3,child2,child1):
    print("the youngest child is",child3)
my_f(child1="emilk",child2="tobias",child3="linus")


#** Default parameter value
def myf(country="north korea "):
    print("i am from "+country)
myf("afghanistan")
myf("iran")
myf()




    








    


    
