tuple1= ("seyb","jaam","Aam")
print(tuple1[-2])

tuple1= ("seyb","jaam","Aam")
print(tuple1[2])

tuple1= ("seyb","jaam","Aam","angur", "anaar","santara")
print(tuple1[2:5])
print(tuple1[-5])
y = list(tuple1)
y[1] = "kiwi"
tuple1=tuple(y)
print(tuple1)
