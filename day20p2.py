""" python has several functions for creating reading updating and deleting files

file handling
the key functions for working with file in oythion is the open dunction

the open() function takes two parameters filename and mode

there are four different methods (modes for opening a file ):

"""
## R ("r") read - default value  opens a file for reading ....error if the file does not exits
## ("a") append - opens  a files for apppending ,,,,,,creates the files if it  does not exits
##("w") - write  opens a file for writing creates the file if it does not exits
## ("x ") create - creates a specific file , returns an eroor if the file exist

"""
in addition u can speify if the file should be handled as binary or text mode
"t " - text default calue - text mode
"b " - binary binary mode (eg image )"""


#example
f = open("demotxt.txt","r")
print(f.read())


# opening and reading the file using  full path
f = open("C:\\Users\\AIT\\AppData\\Local\\Programs\\Python\\Python313\\demo.txt","r")
print(f.readline())
print(f.readline())
print(f.readline())
print(f.readline())
print(f.read())

f.close()

f=open("demotxt.txt","r")
for  x in f:
    print(x)
f.close()



## 
f = open("demo4.txt","a")
f.write ("fsjghggggggwriting in the new file demo1.txt  now the file has more context")
f.close()
f=open("demo4.txt","r")
print(f.read())
f.close()

print()
###
f = open("demofile2.txt", "a")
f.write("Now the file has more content!")
f.close()

# Read after appending
f = open("demofile2.txt", "r")
print(f.read())
f.close()

f = open("demofile2.txt", "w")
f.write("Woops! I have deleted the content!")
f.close()

# Read after overwriting
f = open("demofile2.txt", "r")
print(f.read())
f.close()

f = open("myfile.txt", "x")
f.close()
f = open("myfile.txt", "w")

f.close()
