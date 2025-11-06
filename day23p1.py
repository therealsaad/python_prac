"""import tkinter
window =tkinter.Tk()
#to remane the title  of the window
window.title("therealsaad")
#pack is used to show the object in the window
Label = tkinter.Label(window,text ="welcome to the tkinter").pack()
window.mainloop()
import tkinter
window=tkinter.Tk()
#to rename the title of the window
window.title("therealsaad")
Label = tkinter.Label(window,text="welcome to the tkinter ").pack()
button_widget=tkinter.Button(window,text="welcome").pack()
window.mainloop()

window=tkinter.Tk()
#to rename the title of the window
window.title("therealsaad")
Label = tkinter.Label(window,text="welcome to the tkinter ").pack()
button_widget=tkinter.Button(window,text="welcome").pack()
window.mainloop()


import tkinter
window=tkinter.Tk()
window.title("GUIIIIIIII")
#u will create two text labels namely ' username'and 'password' and and two input label for them]
tkinter.Label(window,text="username").grid(row=0)
#username is placed on position 00 (row - 0 and col;umne -0)
#'entry class is used to display the inpuyt field for user name text Label
tkinter.Entry(window).grid(row=0,column =1)
#first input field is placed on position 01(row = 0 and columne =1)
tkinter.Label(window,text="password").grid(row=1,column=0)
#password is placed on position 11(row  -1  and colume 1)
tkinter.Entry(window).grid(row=1,column=1)
#second input-fields is placed on the position 1 (row-1and column -1 )
#checkbutton class is for creating a check button  which will take a columspan of width two (covers two column)

# BIIInding or commnad function
import tkinter
#lets  create the tkinter window
window =tkinter.Tk()
window.title("Gui")
#creating a function called
def data():
    tkinter.Label(window,text ="Gui with tkinter ").pack()

tkinter.Button(window,text ="click me !",command=data).pack()
data()
window.mainloop()

"""
import tkinter
#lets  create  the tkinter window
window = tkinter.Tk()
window.title("therealsaad")
# you will create the three different functions for three differents events
def left_click(event):
    tkinter.Label(window,text="saad  left click ").pack()
def mid_click(event):
    tkinter.Label(window,text="saad mid click").pack()
def right_click(event):
    tkinter.Label(window,text="right  saad click ").pack()


    
window.bind("<Button-1>",left_click)
window.bind("<Button-2>",mid_click)
window.bind("<Button-3>",right_click)
window.mainloop()




























