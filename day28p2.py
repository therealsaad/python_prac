import tkinter as tk
import mysql.connector

mydb=mysql.connector.connect(
    host ="localhost",
    user="root",
    password="",
    database ="saaddb"

    )
mycursor = mydb.cursor()

def save():
    username = t1.get()
    password = t2.get()

    if username and password:
        sql ="INSERT INTO task values (%s,%s)"
        val= (username , password)
        mycursor.execute(sql,val)
        mydb.commit()
        print("data daved")
    else:
        print("please fill in the fields ")

window =tk.Tk()
window.title("GUI")
#usr
tk.Label(window,text="username").grid(row=0, column =0)

t1=tk.Entry(window)
t1.grid(row=0,column=1)

tk.Label(window,text="password").grid(row=1,column=0)
t2=tk.Entry(window,show="*")
t2.grid(row=1,column=1)

tk.Checkbutton(window,text="keep me logged in ").grid(row =2,columnspan=2)

tk.Button(window , text = "save", command= save).grid(row=3,columnspan =2)
window.mainloop()
