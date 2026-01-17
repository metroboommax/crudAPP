#create a sign for pack geometry using the attributes below
from tkinter import *
import tkinter.messagebox as message
def SignIn():
    Username = ent1.get()
    Password = ent2.get()
    if Username =="" or Password =="":
        message.showerror("Prompt", "Empty record not allowed, please fill the form!")
    else:
        message.showinfo("Alert", "Your record has been submitted successfully!")

page = Tk()
page.geometry("400x250+0+0")
page.resizable(0,0)
page.title("Sign in area")
page.configure(background="#aaaaff")

lbl=Label(page, text="Sign In Area", bg="#aaf",
         fg="white",font=("sanserif", 20, "bold"))
lbl.pack(side="top")
lbl1=Label(page, text="Username(Email):",background="#aaf", fg="black",
             font=("sanserif", 14))
lbl1.pack()
ent1=Entry(page, width=50, relief="flat")
ent1.pack()

lbl2=Label(page, text="Password:",background="#aaf", fg="black",
             font=("sanserif", 14))
lbl2.pack()
ent2=Entry(page, width=50, relief="flat", show="*")
ent2.pack()

btn=Button(page, text="SIGN IN", width=20, fg="white", bg="red", command=SignIn)
btn.pack(pady=20)
page.mainloop()