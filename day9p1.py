# split string
a="hello , betu"
print(a.split (","))
#dictionaries
#dictonariies are changable meanig that we can change add or remove ite,m aftewr the dictionaries has been created

#duplicates not allowed
exampleofdic={
    "brand":"ford",
    "electric":False,
    "year":1999,
    "color":["lal","peela", "neela" ]
    }
print(exampleofdic["year"])
x=exampleofdic["color"]
print(x)

#GET KEYS

#the key () method
#print(exampleofdic.key(1999)) ===== X
y = exampleofdic.keys()
print(y)

#getting the value of the keys
z= exampleofdic.get("year")
print(z)

#adding the key and 
a= exampleofdic.keys()
print(a)
exampleofdic["year"]="1971"
print(a)





