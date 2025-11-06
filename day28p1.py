import mysql.connector

xdb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password ="",
    database="saaddb"
    )

mxcursor = xdb.cursor()
sql = "INSERT INTO student values (205,'rayyan','mca','2025-05-01',8686868282,'email@gmail.com','delhi')"
mxcursor.execute("SELECT * FROM student")

myresult = mxcursor.fetchall()

for x in myresult:
  print(x)
mxcursor.execute(sql)
xdb.commit()
print(mxcursor.rowcount,"record inserted")
for x in student:
    print(x)











