import mysql.connector

mydb = mysql.connector.connect(
    host ="localhost",
    user= "root",
    password = "",
    database = "saaddb"
    )
print(mydb)

mycursor = mydb.cursor()

sql = "INSERT INTO student values (342,'syed rafe','B-tech','2025-05-08','8446969075','shoebasif7@gmail.com','aurangabad')"
sql1 = "delete from student where student_id = 4"
sql2 = "select *from student"
mycursor.execute(sql)
mycursor.execute(sql1)

mycursor.execute("SELECT *FROM student")


myresult = mycursor.fetchall()
for x in myresult:
    print(x)
