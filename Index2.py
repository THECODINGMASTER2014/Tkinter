from tkinter import*
from datetime import date

window = Tk()
window.title('Getting started with Tkinter')
window.geometry('400x300')

lbl = Label(window, text='Hey There', fg ="white", bg="blue", height = 1, width = 300)
name_lbl = Label (text = "Full Name", bg="#3894D1")
name_entry  = Entry()

def display():
    name = name_entry.get()
    global message
    message = "Welcome to the Application! \nToday's Date  is : "
    greet = "Hello " + name + "\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())
text_box = Text(height=3)

btn = Button(text = "Begin", command=display, height = 1, bg = "#1261A0", fg = 'white')

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()


