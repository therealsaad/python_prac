print()
from tkinter import *
#let's  create the tkinter window
window =Tk()
window.geometry("312x324")
window.resizable(0,0)
window.title("calculator")
#function
def btn_click(item):
    global expression
    expression +=str(item)
    input_text.set(expression)
def btn_clear():
    global expression
    expression = ""
    input_text.set("")


def btn_equal():
    global expression
    result = str(eval(expression))
    input_text.set(result)
    expression = ""
expression = ""
input_text = StringVar()
# ui layout

input_frame = Frame(window,width=312,height=50,bd=0,highlightbackground="black",highlightthickness=1)
input_frame.pack(side=TOP)

input_field = Entry(input_frame,font=('arial',18,'bold'),textvariable=input_text,width=50,bg ="#eee",bd =0, justify=RIGHT)
input_field.grid(row=0,column =0)
input_field.pack(ipady=10)

btns_frame= Frame(window,width=312,height=272.5,bg = "grey")
btns_frame.pack()
#buttons ()
Button(btns_frame,text="C",width=21,height = 3 , command = btn_clear).grid(row = 0 ,column=0,columnspan=2)
Button(btns_frame,text = "/",width=10,height=3,command =lambda:btn_click("/")).grid(row=0,column=2)
Button(btns_frame,text = "*",width=10,height=3,command =lambda:btn_click("*")).grid(row=0,column=3)
#row2
Button(btns_frame,text = "7",width=10,height=3,command =lambda:btn_click("7")).grid(row=1,column=0)
Button(btns_frame,text="8",width=10,height = 3 , command = lambda:btn_click("8")).grid(row = 1 ,column=1)
Button(btns_frame,text = "9",width=10,height=3,command =lambda:btn_click("9")).grid(row=1,column=2)
Button(btns_frame,text="-",width=10,height = 3 , command = lambda:btn_click("-")).grid(row = 1 ,column=3 )
#row3
Button(btns_frame,text = "4",width=10,height=3,command =lambda:btn_click("4")).grid(row=2,column=0)
Button(btns_frame,text="5",width=10,height = 3 , command = lambda:btn_click("5")).grid(row = 2 ,column=1 )
Button(btns_frame,text = "6",width=10,height=3,command =lambda:btn_click("6")).grid(row=2,column=2)
Button(btns_frame,text = "+",width=10,height=3,command =lambda:btn_click("+")).grid(row=2,column=3)
#row4
Button(btns_frame,text="1",width=10,height = 3 , command = lambda:btn_click("1")).grid(row = 3 ,column=0 )
Button(btns_frame,text = "2",width=10,height=3,command =lambda:btn_click("2")).grid(row=3,column=1)
Button(btns_frame,text="3",width=10,height = 3 , command = lambda:btn_click("3")).grid(row = 3 ,column=2 )
Button(btns_frame,text = "=",width=10,height=7,command =btn_equal).grid(row=3, column=3 ,rowspan=2)
#row 5
Button(btns_frame,text = "0",width=21,height=3,command =lambda:btn_click("0")).grid(row=4, column=0 ,columnspan=2)
Button(btns_frame,text = ".",width=10,height=3,command =lambda:btn_click(".")).grid(row=4,column=2)

# you can
window.mainloop()



    
