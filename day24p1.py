import tkinter
import tkinter.messagebox

window =tkinter.Tk()
window.title("GUI")

tkinter.Label(window,text ="username").grid(row=0)
#entry for username input
tkinter.Entry(window).grid(row=0,column=1)

tkinter.Label(window,text="password").grid(row=1)
tkinter.Entry(window).grid(row =1 , column=1)
#checkbutton (acrodd two columns )
tkinter.Checkbutton(window,text="keep me logged IN ").grid(columnspan=2)


def dara():
    tkinter.Label (window,text= "guio with tkinter").grid(column=3)

    
tkinter.Button(window,text="click me", command=dara).grid(row=3)


tkinter.messagebox.showinfo("alert,message,","this is just a alerrt message")

response = tkinter.messagebox.askquestion("tricky question","do you love ")
if response =="yes":
    tkinter.Label(window,text="yes , offcourse i love ").grid(row =4)
else:
    tkinter.Label(window,text="no, i dont love").grid(row=4
)
window.mainloop()










