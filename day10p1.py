#print()
#get .values() method will return a list of all the values that are in the dictionary
car ={
    "brand":"honda",
    "model":"civic",
    "year":1998
    }
x=car.values()
"""print(x)
z=car.items()"""

#  change in year
x=car.items()
print(x)

car["year"]=2020
print(x)


# check if key exists using if statement
if "model" in car:
    print(car.get("model"),"yes,'model' is one of the key in the car dictionary")

#change the value
car["year"]=1798
print(x)
car.update({"year":1888})
print(x)
#adding the items
car["color"]="red"
print(x)
# update dictionary >>update()
car.update({"color":"red"})
#remove items using >>pop()

car.pop("color")
print(x)

# remove using  popitem()
"""car.popitem()
car.popitem()"""
car.popitem()
print(x)


#del keyword can also delete the dictionary completely
"""del car"""
# print(car) shows deleted()


# clear()
car.clear()
print(car)

listA1=["a","c",True]
tupleB1=("b","d",False)
setC1={"e","f",True,False}










    
