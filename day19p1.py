print()
import math
import datetime
import mymodule
import platform

x = math.ceil(1.4)
y = math.floor(1.4)
print(x)
print(y)
x=datetime.datetime.now()
print(x)
print()
x = datetime.datetime(2018, 6, 1)
print(x.strftime("%B"))
print(x.strftime("%A"))
print(abs(-7))
print(pow(2,3))
print(min(5,-6),max(5,5*3))
print(math.ceil(math.pi)," ",math.floor(math.pi)," ",math.sqrt(math.pi))

x = platform.system()
print(x)

y = dir(platform)
print(y)


try:
    print(z)
except:
        print("An exception occured")
print()
print()
print()
print()
print()
z = math.pi,"shoieb"

if (0 != 0):
    print(0)
else:
    print("none")
try:
    print(z(0))
except NameError:
    print("variable x is not defined")
except:
    print("something else is the error ")
## trying except and else with
try:
    print("hlw")
except:
    print("something went wronmg")
else:
    print("nothing wnt wrong")
finally:
    print("the 'trys anda exception' is finisheds")

"""x = -1
if x < 0:
    raise Exception("Sorry, no numbers below zero")
"""
x = "hello"
try:
    if not type(x) is int:
        raise TypeError("Only integers are allowed")
    except:
        print()
        
    
price = 49
txt ="the pricdeas is {} dolllarsssssss"
print(txt.format(price))











