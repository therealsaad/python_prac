# Arrays in python does not have built in support for array

# python classes object
 # python is an object oreinted language
class Person:
    def __init__(self, n, a):
        self.name = n
        self.age = a

p1 = Person("John", 36)

print(p1.name)
print(p1.age)
print()

class person:
    def __init__(self,n,a):
        self.name = n
        self.age = a

p1 =person("joy",16)

print()
print(p1.age)


#create a child class

class person:
    def __init__(self,f,l):
        self.firstname = f
        self.lastname = l

    def printname(self):
            print(self.firstname,self.lastname)


class student(person):
    pass
x=student("mike","olsen")
x.printname()

class person:
    def __init__(self,fname,lname):
        self.firstname=fname
        self.lastname= lname

    def printname(self):
        print(self.firstname,self.lastname)
    
class student(person):
    def __init__(self,fname,lname):
        person.__init_(self,fname,lname)
    x=student("mike","olsen")
    x.printname()
    
    


        
