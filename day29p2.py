import tkinter
from tkinter import font
import mysql.connector

print("hello world")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="saaddb"
)
mycursor = mydb.cursor()


window = tkinter.Tk()
window.title("Employee Form")



def save():
    Employee_ID = t1.get()
    Employee_name = t2.get()
    Employee_age = t3.get()
    Employee_salary = t4.get()

    if Employee_ID and Employee_name and Employee_age and Employee_salary:
        try:
            sql = "INSERT INTO employee (Employee_ID, Employee_name, Employee_age, Employee_salary) VALUES (%s, %s, %s, %s)"
            val = (Employee_ID, Employee_name, Employee_age, Employee_salary)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Data Daved!")
            t1.delete(0, tkinter.END)
            t2.delete(0, tkinter.END)
            t3.delete(0, tkinter.END)
            t4.delete(0, tkinter.END)
    
            

        except Exception as e:
            print("Error saving data")
    else:
        print("Please fill all the fields.")
  

    

def update():
    Employee_ID = t1.get()
    Employee_name = t2.get()
    Employee_age = t3.get()
    Employee_salary = t4.get()

    if Employee_ID and Employee_name and Employee_age and Employee_salary:
        try:
            sql = "UPDATE employee SET Employee_name=%s, Employee_age=%s, Employee_salary=%s WHERE Employee_ID=%s"
            val = (Employee_name, Employee_age, Employee_salary, Employee_ID)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Data updated suvessfully!")
            t1.delete(0, tkinter.END)
            t2.delete(0, tkinter.END)
            t3.delete(0, tkinter.END)
            t4.delete(0, tkinter.END)
            
        except Exception as e:
            print("Error updating data: {e}")
    else:
        print("Please fill all fields to update.")
    

def delete():
    Employee_ID = t1.get()
    if Employee_ID:
        try:
            sql = "DELETE FROM employee WHERE Employee_ID=%s"
            val = (Employee_ID,)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Data deleted successful")
        except Exception as e:
            print("Error deleting data")
    else:
        print("Employee_ID is required to delete.")

        

def search():
    Employee_ID = t1.get()
    if Employee_ID:
        try:
            sql = "SELECT Employee_name, Employee_age, Employee_salary FROM employee WHERE Employee_ID=%s"
            val = (Employee_ID,)
            mycursor.execute(sql, val)
            result = mycursor.fetchone()
            if result:
                t2.delete(0, tkinter.END)
                t2.insert(0, result[0])

                t3.delete(0, tkinter.END)
                t3.insert(0, result[1])

                t4.delete(0, tkinter.END)
                t4.insert(0, result[2])
                print("Data loaded!")
            else:
                print("No record found.")
        except Exception as e:
            print("Error during searc")
    else:
        print("Please enter Employee_ID to search.")


tkinter.Label(window,text ="TALHA  & Co.",font=("Arial", 20),bg="#fff").grid(row = 1,column = 3,rowspan =2)
tkinter.Label(window, text="Employee_ID").grid(row=3, column=2)
t1 = tkinter.Entry(window)
t1.grid(row=3, column=3)

tkinter.Label(window, text="Employee_name").grid(row=4, column=2)
t2 = tkinter.Entry(window)
t2.grid(row=4, column=3)

tkinter.Label(window, text="Employee_age").grid(row=5, column=2)
t3 = tkinter.Entry(window)
t3.grid(row=5, column=3)

tkinter.Label(window, text="Employee_salary").grid(row=6, column=2)
t4 = tkinter.Entry(window)
t4.grid(row=6, column=3)

tkinter.Button(window, text="  Save    ", command=save).grid(row=7, column=1,pady=8)
tkinter.Button(window, text="  Update", command=update).grid(row=7, column=2,pady=8)
tkinter.Button(window, text= "  Delete  ", command=delete).grid(row=7, column=3,pady=7)
tkinter.Button(window, text="  Search   ", command=search).grid(row=7, column=4,pady=8)
tkinter.Button(window,text = "   X  ",command =exit).grid(row =1,column = 6)
tkinter.Button(window,text = "clear",command=quit).grid(row = 2 ,column =7)


window.mainloop()
