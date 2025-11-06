""" write a progam that computers the net amout of a bank account based a transaction log
from  console input  that trasaction log format log is shown
D 100
W 200

d means deposite while w means withdrawal
suppose the following input is supplied to the program
D 300
D 300
W 200
D 100

then the output should be :
500"""
#sol

netAmount =0
while True :
    s = input()
    if not s :
        break
    values = s.split(" " )
    operation = values[0]
    amount = int(values[1])
    if operation =="D":
        netAmount+=amount
    elif operation =="w":
            netAmount-=amount
    else:
        pass
print(netAmount)
