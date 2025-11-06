tuple1=("x","y","O","R")
y=list(tuple1)
y[2]="S"
y.append(";")
y.sort()
y.extend("s")

tuple1= tuple(y)
print(tuple1)
#unpacking tuple
tuple1=("apple","orange ","kiwi", "mango ","raspberry ","cherrry " )
(green , yellow , *black ) = tuple1
print(black)

# unpacking using asterik
tuple1=("apple","orange ","kiwi", "mango ","raspberry ","cherrry " )
(green  , yellow ,*black , white ) = tuple1
print(white)

#add a list of value the  'tropic' variable;
tuple1=("apple","orange ","kiwi", "mango ","raspberry ","cherrry " )
(green ,*tropic,red)= tuple1

print(tropic)

#loop through a tuple
tuple1=("apple","orange ","kiwi", "mango ","raspberry ","cherrry " )
for x in tuple1:
    print(x)
    
#loop through the index number
tuple1=("apple","orange ","kiwi", "mango ","raspberry ","cherrry " )
for i in range(len(tuple1)):
    print(tuple1[i])

# using a while loop
tuple2 =("a","b","c","d","e")
i=1
while i<len(tuple2):
    print(tuple2[i])
    i =i +1
# joining two tuple
tuple3= tuple1+tuple2
print(tuple3)

# multiply the tuples

tuple4 = tuple3*2
print(tuple4)

# sets
#sets are used to store multiple items in a single variable 













  
