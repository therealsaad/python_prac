import tkinter as tk
import mysql.connector


mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="saaddb"
)
mycursor = mydb.cursor()

def open_purchase_window(root):  
    purchase_window = tk.Toplevel(root)
    purchase_window.title("(Purchase)")
    purchase_window.geometry("800x600")

    def save():
        purchase_ID = t1.get()
        item = t2.get()
        qty = t3.get()
        price = t4.get()
        total = t5.get()
        note_or_description = t6.get()
        
        if purchase_ID and item and qty and price and total and note_or_description:
            try:
                sql = "INSERT INTO purchase (purchase_ID, item, qty, price, total, note_or_description) VALUES (%s, %s, %s, %s, %s, %s)"
                val = (purchase_ID, item, qty, price, total, note_or_description)
                mycursor.execute(sql, val)
                mydb.commit()
                print("Data Saved!")
                t1.delete(0, tk.END)
                t2.delete(0, tk.END)
                t3.delete(0, tk.END)
                t4.delete(0, tk.END)
                t5.delete(0, tk.END)
                t6.delete(0, tk.END)
                
            except Exception as e:
                print("Error:", e)
        else:
            print("Fill all fields.")

    def update():
        purchase_ID = t1.get()
        item = t2.get()
        qty = t3.get()
        price = t4.get()
        total = t5.get()
        note_or_description = t6.get()
        if purchase_ID and item and qty and price and total and note_or_description:
            try:
                sql = "UPDATE purchase SET purchase_ID=%s, item=%s, qty=%s, price=%s, total=%s, note_or_description=%s WHERE purchase_ID=%s"
                val = (purchase_ID, item, qty, price, total, note_or_description, purchase_ID)
                mycursor.execute(sql, val)
                mydb.commit()
                print("Updated.")
                clear_fields()
            except Exception as e:
                print("Error:", e)
        else:
            print("Fill all fields.")

    def delete():
        purchase_ID = t1.get()
        if purchase_ID:
            try:
                sql = "DELETE FROM purchase WHERE purchase_ID=%s"
                val = (purchase_ID,)
                mycursor.execute(sql, val)
                mydb.commit()
                print("Deleted.")
                clear_fields()
            except Exception as e:
                print("Error:", e)
        else:
            print("Provide purchase_ID to delete.")

    def search():
        purchase_ID = t1.get()
        if purchase_ID:
            try:
                sql = "SELECT item, qty, price, total, note_or_description FROM purchase WHERE purchase_ID=%s"
                val = (purchase_ID,)
                mycursor.execute(sql, val)
                result = mycursor.fetchone()
                if result:
                    t2.delete(0, tk.END)
                    t2.insert(0, result[0])
                    t3.delete(0, tk.END)
                    t3.insert(0, result[1])
                    t4.delete(0, tk.END)
                    t4.insert(0, result[2])
                    t5.delete(0, tk.END)
                    t5.insert(0, result[3])
                    t6.delete(0, tk.END)
                    t6.insert(0, result[4])
                else:
                    print("Not found.")
            except Exception as e:
                print("Error:", e)
        else:
            print("Provide ID to search.")

    def calculate_total(event=None):
        try:
            qty = float(t3.get())
            price = float(t4.get())
            total = qty * price
            t5.delete(0, tk.END)
            t5.insert(0, str(total))
        except ValueError:
            t5.delete(0, tk.END) 

    def clear_fields():
        t1.delete(0, tk.END)
        t2.delete(0, tk.END)
        t3.delete(0, tk.END)
        t4.delete(0, tk.END)
        t5.delete(0, tk.END)
        t6.delete(0, tk.END)

    def show_all():
        try:
            sql = ("SELECT *FROM purchase")
            mycursor.execute(sql,)
            rows = mycursor.fetchall()
            result_box.delete("1.0", tk.END)
            for row in rows:
                result_box.insert(tk.END, f"ID: {row[0]}, Item: {row[1]}, Qty: {row[2]}, Price: {row[3]}, Total: {row[4]}, Notes: {row[5]}\n")
        except Exception as e:
            result_box.delete("1.0", tk.END)
            result_box.insert(tk.END, f"Error fetching data: {e}")

    
    tk.Label(purchase_window, text="purchase_ID").grid(row=0, column=0, padx=10, pady=5)
    t1 = tk.Entry(purchase_window)
    t1.grid(row=0, column=1)

    tk.Label(purchase_window, text="item").grid(row=1, column=0, padx=10, pady=5)
    t2 = tk.Entry(purchase_window)
    t2.grid(row=1, column=1)

    tk.Label(purchase_window, text="qty").grid(row=2, column=0, padx=10, pady=5)
    t3 = tk.Entry(purchase_window)
    t3.grid(row=2, column=1)
    t3.bind("<KeyRelease>", calculate_total)

    tk.Label(purchase_window, text="price").grid(row=3, column=0, padx=10, pady=5)
    t4 = tk.Entry(purchase_window)
    t4.grid(row=3, column=1)
    t4.bind("<KeyRelease>", calculate_total)

    tk.Label(purchase_window, text="total").grid(row=4, column=0, padx=10, pady=5)
    t5 = tk.Entry(purchase_window)
    t5.grid(row=4, column=1)

    tk.Label(purchase_window, text="NOTES").grid(row=5, column=0, padx=10, pady=5)
    t6 = tk.Entry(purchase_window)
    t6.grid(row=5, column=1)

  
    tk.Button(purchase_window, text="Save", command=save).grid(row=6, column=0, pady=10)
    tk.Button(purchase_window, text="Update", command=update).grid(row=6, column=1, pady=10)
    tk.Button(purchase_window, text="Delete", command=delete).grid(row=7, column=0, pady=10)
    tk.Button(purchase_window, text="Search", command=search).grid(row=7, column=1, pady=10)
    tk.Button(purchase_window, text="Show All", command=show_all).grid(row=8, column=0, pady=10)
    tk.Button(purchase_window, text="Close", command=purchase_window.destroy).grid(row=8, column=1, pady=10)

    
    result_box = tk.Text(purchase_window, height=15, width=90)
    result_box.grid(row=9, column=0, columnspan=3, padx=10, pady=10)
