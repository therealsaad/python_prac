from tkinter import *
from PIL import Image, ImageTk, ImageEnhance

from math import sqrt

# Create window
window = Tk()
window.geometry("400x500")
window.title("Calculator")

# Variables
expression = ""
input_text = StringVar()

# Load and process background image with opacity effect
bg = Image.open("1.jpg").convert("RGBA")
bg = bg.resize((400, 500))

# Create white transparent overlay
overlay = Image.new("RGBA", bg.size, (255, 255, 255, 180))
bg = Image.alpha_composite(bg, overlay)

bg_image = ImageTk.PhotoImage(bg)


bg_label = Label(window, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Send background to back (like z-index -1)
bg_label.lower()

# Now normal widgets
label = Label(window, text="Therealsaad", font=("Arial", 20))
label.pack(pady=20)

# Input field frame
input_frame = Frame(window, width=400, height=50, bd=0)
input_frame.pack(side=TOP)

input_field = Entry(input_frame, font=('arial', 20, 'bold'), textvariable=input_text,
                    width=25, bg="#f2f2f2", bd=5, justify=RIGHT)
input_field.grid(row=0, column=0)
input_field.pack(ipady=10)

# Add 
# Functions
def btn_click(item):
    global expression
    expression += str(item)
    input_text.set(expression)

def btn_clear():
    global expression
    expression = ""
    input_text.set("")

def btn_equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

def btn_sqrt():
    global expression
    try:
        result = str(sqrt(float(expression)))
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

def btn_square():
    global expression
    try:
        result = str(eval(expression)**2)
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

def btn_percent():
    global expression
    try:
        result = str(eval(expression)/100)
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

def btn_negate():
    global expression
    try:
        if expression:
            if expression.startswith('-'):
                expression = expression[1:]
            else:
                expression = '-' + expression
            input_text.set(expression)
    except:
        input_text.set("Error")


# Button frame
btns_frame = Frame(window, bg="white")
btns_frame.pack()

# ===== Buttons =====
buttons = [
    ("C", btn_clear), ("+/-", btn_negate), ("%", btn_percent), ("/", lambda: btn_click("/")),
    ("7", lambda: btn_click("7")), ("8", lambda: btn_click("8")), ("9", lambda: btn_click("9")), ("*", lambda: btn_click("*")),
    ("4", lambda: btn_click("4")), ("5", lambda: btn_click("5")), ("6", lambda: btn_click("6")), ("-", lambda: btn_click("-")),
    ("1", lambda: btn_click("1")), ("2", lambda: btn_click("2")), ("3", lambda: btn_click("3")), ("+", lambda: btn_click("+")),
    ("√", btn_sqrt), ("0", lambda: btn_click("0")), (".", lambda: btn_click(".")), ("=", btn_equal),
    ("x²", btn_square)
]

# Place buttons on grid
row_val = 0
col_val = 0
for (text, command) in buttons:
    if text == "x²":
        Button(btns_frame, text=text, width=44, height=2, command=command).grid(row=5, column=0, columnspan=4, pady=5)
        continue
    Button(btns_frame, text=text, width=10, height=2, command=command).grid(row=row_val, column=col_val, padx=1, pady=1)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1


window.mainloop()
