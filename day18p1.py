print()
print("its our day15 of learning python ")
print()

#we have completed itereator
"""msd="mahendra singh dhoni"
msditer = iter(msd)

print(next(msditer))
print(next (msditer))
print(next(msditer))
print(next (msditer))
print(next (msditer))
print(next (msditer))
print(next (msditer))
print(next(msditer))
print()
print(next (msditer))
print(next(msditer))
print(next (msditer))
print(next (msditer))
print(next (msditer))
print(next (msditer))
print()
print(next(msditer))
print(next (msditer))
print(next(msditer))
print(next (msditer))
print(next (msditer))
print(next (msditer))

"""
#stopitereation example
"""class myi:
    def __iter__(self):
        self.s=0
        return self
    def __next__(self):
        if self.s <= 50:
            x=self.s
            self.s+=5
            return x
        else:
            raise StopIteration
myc = myi()
myiter = iter(myc)
for x in  myiter:
    print(x)"""

#Importing Custom Module and Calling Function :
import mymodule as md
md.greeting("johnathan")

a = md.person1["age "]
print(a)

import platform
x = platform.system()
print(x)

y = dir(platform)
print(y)



###display current time and date
import datetime
x= datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%B"))
x = datetime.datetime(2020,7,22)
print(x)
print(x.strftime("%A"))


## minimum and maxiumumm
x = min(-2,0,10,23)
y= max(-5,-15,-14)
z=y+x
print(z)
print(x)
print(y)

# absolute value using abs();

x =abs(-77.25)
print(x)

## x = powerss
x= pow(2,2)
print(x)


##import mathhhhs
import math
x=math.sqrt(64)
print(x)
y = math.ceil(1.4)
z=math.floor(1.4)
print(y)
print(z)
x=math.pi
print(x+pow(14,3))












