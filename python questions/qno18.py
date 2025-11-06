""" A website requires the user to input username and password to register write a program to check the
of password input byuser following are the createria the password
1 . at least 1 letter between [a-z]
2. at least 1 number between [0-9]
3.  at least 1 letter between [A-Z]
4. at least 1 character from[@#$]
5 . Mnimum length of transaction password:6
6. maximum length of transaction password : 12


your program should accept a sequence of comma seprated password and will chekc them according to the above critereia password
that are to be printed , each seprated by a comma ,
example"""

import re
value = []
items =[x for x in input ().split(',')]
for p in items:
    if len(p)<6 or len(p)>12:
        continue
    else:
        pass
    if not re.search("[a-z]",p):
        continue
    elif not re.search("[0-9]",p):
        continue
    elif not re.search("[A-Z]",p):
        continue
    elif not re.search("[@#$]",p):
        continue
    elif re.search("\s ",p):
        continue
    else :
        pass
    value.append(p)
print(",".join(value))



















