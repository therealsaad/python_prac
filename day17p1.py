# itereators


tuple1="apple"
myit=iter(tuple1)

print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print()
print()

#LOOPING THROUGH THE ITEREATORS
print()
print("LOOPING THROUGH THE ITEREATORS")

class numb:
    def __iter__(self):
        self.a=1
        return self
    def __next__(self):
        x=self.a
        self.a+=1
        return x

myclass = numb()
myiter = iter(myclass)
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))

#STOP AFTER 20 ITEREATION
print()
print("STOP AFTER 20 ITEREATION")

class mynumber:
    def __iter__(self):
        self.a=1
        return self
    def __next__(self):
        if self.a <=7:
            x = self.a
            self.a+=1
            return x
        else:
            raise StopIteration

myc=mynumber()
myt=iter(myc)

for x in myt:
    print(x)
print()
print()
print("Local Scope Variable")

####Local Scope Variable :
def func():
    x=300
    print(x)

func()

#Function Inside Function Accessing Local Variable :
print()
print("Function Inside Function Accessing Local Variable :")

def fc():
    x=500
    def innerfc():
        print(x)
    innerfc()
fc()
##Global Scope Variable :
x =800
def fc():
    print(x)
fc()
print(x)



###Local vs Global Variable with Same Name :
print()
print("\Local vs Global Variable with Same Name :")

x=400
def m():
    x=200
    print(x)
m()
print(x)
print()

##global keyword
print("global keyword")
def myfu():
    global x
    x=456
myfu()
print(x)
    



