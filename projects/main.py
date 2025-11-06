import tkinter as tk
from purchase_window import open_purchase_window

def open_sale_window():
    sale_window = tk.Toplevel(root)
    sale_window.title("Sale")
    sale_Label = tk.Label(sale_window, text="SALE", font=('Arial', 20, 'bold'))
    sale_Label.pack(pady=30)

def open_stock_window():
    stock_window = tk.Toplevel(root)
    stock_window.title("Stock")
    stock_Label = tk.Label(stock_window, text='STOCK', font=('Arial', 20, 'bold'))
    stock_Label.pack(pady=30)


root = tk.Tk()
root.title("Main Window")
root.geometry("300x250")

btn_sale = tk.Button(root, text="Sale", width=20, height=2, command=open_sale_window)
btn_purchase = tk.Button(root, text="Purchase", width=20, height=2, command=lambda: open_purchase_window(root))
btn_stock = tk.Button(root, text="Stock", width=20, height=2, command=open_stock_window)

btn_sale.pack(pady=10)
btn_purchase.pack(pady=10)
btn_stock.pack(pady=10)

root.mainloop()
