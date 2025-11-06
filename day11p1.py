#revision
#list
#set
#tuple
""" append() , add() , update() ,remove()     ,pop(),    clear(),  del(),                                                                                                                                                                           """
list1=["co2","he","li","br"]
tuple1=("NO2","ne","ar","zi")
set1={"li","sc","ti","vi"}

#dictionaries
dblock= {
    "elements":"titanium",
    "group": 4,
    "period":4,
    "atomic_number":22,
    "atomic_weight":47.86,
    "Electronic Configuration": "[Ar] 3d² 4s²"
    }
x=dblock.values()
print(x)
if "sc" in set1:
    print("yes, all_transition elements are in_ D-block but all_D-block elements are not_ transition elements:")
list1.append("hy")
print(list1)
print(tuple1)

"""python condition and if statements
usual logical conditions from maths
equals :a==b,
not equals ; a!=b,
less than; a<b,
less thn or equals to; a<=b
greater than ; a>b;
greater than or equalsto ; a>=b;
#if statements and loops"""

a=33.000000000002
b=33.00000000000001


if b>a:
    print(b," is greater than a")
elif a==b:
    print("errorr")
else:
    print(a,"is greater")
    

#short hand
c=10
d=4
if c>d:print(c,"greater")

 # short hand if ..... e;lse
print(c,"is greater") if c>b else print("b1 ")

#one line if else
a= 330
b=223
print(a,"a ") if a>b else print("=") if a == b else print("b")














                                                                                                                                                                                     
