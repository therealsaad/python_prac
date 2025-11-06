""""print()
f=open("demo1.txt","a")
f.write("{asd")
f.close()
f=open("demo1.txt","r")
print(f.read())
f.close()



f=open("day21p2.py","a")
f.write("print()
f=open("demo1.txt","a")
f.write("{asd")
f.close()
f=open("demo1.txt","r")
print(f.read())
f.close()")
f.close()

f=open("day21p2.py","r")
print(f.read())
f.close()"


import os
os.remove("demo1.txt")
import os
if os.path.exists("demo3.txt"):
    os.remove("demo3.txt")
else:
        print("the ile doest not exists")


os.rmdir("sir")
"""



"""
import tkinter
window =tkinter.Tk()
#renameing the title
window.title("GUI")
label =tkinter.Label(window,text="welcome to ait ").pack()
window.mainloop()
"""
"""
import tkinter
window =tkinter.Tk()
window.title ("buttonnnnn")
button_widget= tkinter.Button(window,text="welcome ")
top_frame = tkinter.Frame(window).pack()
bottom_frame = tkinter.Frame(window).pack(side="bottom")
#add widgetrs in the bpoth frame
bt1= tkinter.Button(top_frame,text="1",fg="red").pack()
bt2 = tkinter.Button(top_frame,text="greren",fg="green").pack()

bt3=tkinter.Button(bottom_frame,text="Button4",fg="purple").pack(side="left")
bt4=tkinter.Button(bottom_frame,text="Button2",fg="orange").pack(side="left")

button_widget.pack()
tkinter.mainloop()
"""
import tkinter
from tkinter import *
top = tkinter.Tk()
CheckVar1 = IntVar()
CheckVar2 =IntVar()

tkinter.Checkbutton(
    top,
    text="Machine Learning",
    variable = CheckVar1,
    onvalue =1,
    offvalue =0
    ).grid(row=0,sticky=W)
tkinter.Checkbutton(
    top,
    text ="Deep learning",
    variable = CheckVar2,
    onvalue =1 ,
    offvalue =0
    ).grid(row=1,sticky=W)
top.mainloop()



















