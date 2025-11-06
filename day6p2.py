tuple1= ("HTML Reference","CSS Reference","JavaScript Reference","tailwind")
tuple2=("Python Syntax","Python Comments","Python Variables","Python Data Types")
tuple3=("as",)
tuple4=("asd",)
tuple5= ("SQL Reference","Python Reference","W3.CSS Reference")
tuple6=("Bootstrap Reference","PHP Reference","HTML Colors","Java Reference","Angular Reference","jQuery Reference")
tuple7=("Python Numbers","Python Casting","Python Strings","Python Booleans")
tuple8=("Python Math","Python JSON","Python RegEx","Python PIP","Python Try...Except","Python String Formatting","Python User Input","Python VirtualEnv")
tuple9=("Python Classes/Objects","Python Inheritance","Python Iterators","Python Polymorphism","Python Scope","Python Modules","Python Dates")
tuple10= ("Python Operators","Python Lists","Python Tuples","Python Sets","Python Dictionaries","Python If...Else","Python Match","Python While Loops")
tuple11=("Python For Loops","Python Functions","Python Lambda","Python Arrays","Python OOP")
#using a while loop 
i=0
while i<len(tuple1):
    print(tuple1[i])
    i=i+1
#assign the rest
(rest,inn,*peace)=tuple1
print(peace)

tuple12= tuple1+tuple2+tuple3+tuple1*5
print(tuple12)
tuple13=tuple12*5
print(tuple13)

for i in range (len(tuple13)):
    print(tuple13[i])

print(len(tuple13))

    
