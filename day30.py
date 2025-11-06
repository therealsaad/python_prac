import tkinter as tk
from tkinter import font
import mysql.connector
import os

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="saaddb"
)
mycursor = mydb.cursor()


def open_sale_window():
    sale_window = tk.Toplevel(root)
    sale_window.title("sale")
    sale_Label=tk.Label(sale_window,text ="sale", font=('Arial',20,'bold'))
    sale_Label.pack(pady=30)

def open_purchase_window():
    purchase_window = tk.f=open("D:\\therealsaad\\python\\day31.py","r")
    

    
   
    



def open_stock_window():
    stock_window=tk.Toplevel(root)
    stock_window.title("stock")
    stock_Label = tk.Label(stock_window, text='STOCK',font=('Arial',20,'bold'))
    stock_Label.pack(pady=30)



root =tk.Tk()
root.title("MAIN WINDOW")
root.geometry("300x250")

btn_sale = tk.Button(root,text ="sale",width=20,height=2,command=open_sale_window)
btn_purchase=tk.Button(root,text="Purchase",width=20,height=2,command=open_purchase_window)
btn_stock = tk.Button(root,text="stock",width=20,height=2,command=open_stock_window)


btn_sale.pack(pady=10)
btn_purchase.pack(pady=10)
btn_stock.pack(pady=10)

root.mainloop()



    
