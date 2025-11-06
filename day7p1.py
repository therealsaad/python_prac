A1={"apple","avacado","America","Australia"}
B1={"bananna","butterfly","Babar Azam","bumrah"}
c1={"shuman gill","Siraj ","sarpanch","shami"}
D1={"virat ", "mahi","ROhiteyaa"}
E1={"azhar","pandaya", "rajat patidar","azhar"}
#sets are unchangeable unordered and  unindexed {}
#ignores the duplicate values
print(E1)

#get the length of the set
D1={"virat ", "mahi","ROhiteyaa"}
print(len(D1))

# set data items can be of any data type:
# for ex string , int , and boolean data types

c1={"shuman gill","Siraj ","virat kohli",49/10,True,"shami"}
print(c1)


#the set() constructor

thisset = set(("bananna","butterfly","Babar Azam","bumrah"))
print(thisset)

#access the items you cannot acca items in a set by referring to an index key
#loop through the set , and print the values :
A1={"apple","avacado","America","Australia"}
for x in A1:
    print(x)


# check if banana is present or
B1={"bananna","butterfly","Babar Azam","bumrah"}
print("bananna" in B1)


# add an item to a set using the add ()method:

c1={"shuman gill","Siraj ","sarpanch","shami"}
c1.add("orange  "*4)

print(c1)
# turning tuple into sets 
tuple1=("asd","xyz","sad")
set3= set(tuple1)
print(set3)

#to add items into  from another sets to current sets we use the update method
set4 ={"apple","banana","cherry"}
tropical={"pineapple","mango","papaya"}
set4.update(tropical)
print(set4)


#add any iterable it can be any tuples list dictionaries
set5={"shd","sd","saad","grrr"}
lost=["asd","erytgg",True,14]

set5.update(lost)

print(set5)

#Remove item use () remove or discard()
B1={"bananna","butterfly","Babar Azam","bumrah"}
B1.remove("bananna")
print(B1)
B1.discard("butterfly")
print(B1)


#remove the last item  using pop()

A1={"apple","avacado","America","Australia"}
x=A1.pop()
print(x) #what is deleting
print(A1)

#the clear method empities the set
E1={"azhar","pandaya", "rajat patidar","azhar"}
E1.clear()
print(E1)

# the del key will delet  the set completly
c1={"shuman gill","Siraj ","sarpanch","shami"}
del c1
print(A1)

#joining the two sets '
# the union () method returns a  new set
set6={"virat ", "mahi","ROhiteyaa"}
set7={"bananna","butterfly","Babar Azam","bumrah"}
set8=set6.union(set7)

print(set8)

#the intersection_update ()
#example
#keep the items that exist in both sets x and set y :
x={"apple","banana","cherry"}
y={"google","microsoft","apple"}

x.intersection_update(y)
print(x)
z = x.intersection(y)
print(z)
# returns the common in both the table 





