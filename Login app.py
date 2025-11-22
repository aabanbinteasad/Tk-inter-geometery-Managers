from tkinter import *

root = Tk()

root.title("Login App")

root.geometry("400x500")

l1 = Label(text="Enter your username:")
l1.place(x=50, y=100)

E1 = Entry()
E1.place(x=150, y=100)

l2 = Label(text="Enter your Email:")
l2.place(x=50, y=150)

E2 = Entry()
E2.place(x=150, y=150)

l3 = Label(text="Enter your password:")
l3.place(x=200, y=200)

E3 = Entry()
E3.place(x=300, y=200)

btn = Button(text="Create account", bg="lightblue", fg="black")
btn.place(x=150, y=250)

root.mainloop()