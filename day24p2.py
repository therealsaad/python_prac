import tkinter

# Let's create the Tkinter window
window = tkinter.Tk()
window.title("GUI")

# Load an image using PhotoImage and store it in a variable
icon = tkinter.PhotoImage(file="CNN.png")

# Display the image inside a label
label = tkinter.Label(window, image=icon)
label.pack()

window.mainloop()
