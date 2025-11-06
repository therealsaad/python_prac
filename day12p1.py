
#the break statement


  #it will exit the loops when i is 3
i=1
while i<6:
    print(i)
    if i == 3:
        break
    i+=1

#the continue statement
#continue to the next iteration if i is 3:
"""i =0
while i<6:
    i+=1
    if i==3:
        continue
print(i)"""


#another
while i<6:
    i+=1
    if i==3:
        continue
    print(i+10)
#the else statement
#example
    #print a message once the condition is false
while i<6:
    print(i)
    i+=1
else:
        print(i,"i is no longer less than 6")
        


















