#method 1
# import tkinter
# window = tkinter.Tk()
# window.geometry("400x600+500+0")
# window.resizable(0,0)
# window.title("Registration Page")
# window.configure(background="#ffaaff")
# window.mainloop()

#method 2
# import tkinter as raph
# top = raph.Tk()
# top.geometry("400x600+500+0")
# top.resizable(0,0)
# top.title("Registration Page")
# top.configure(background="#ffaaff")
# top.mainloop()

#method 3
from tkinter import *
import tkinter.messagebox as message
import subprocess as sd
import database as dd
import sqlite3 as sql

def show():
    sd.Popen(["python", "signin.py"])
    ify.destroy()
def login():
    sd.Popen(["python", "signin.py"])
    ify.destroy
# def SignUp():
#     Fullname=ent1.get()
#     Password=entp.get()
#     Address=ent2.get()
#     Email=ent3.get()
#     Contact=ent4.get()
#     Remark=text.get("1.0", "end").strip()
def reg():
    fullname=ent1.get()
    password=entp.get()
    address=ent2.get()
    email=ent3.get()
    contact=ent4.get()
    remark=text.get("1.0", "end").strip()
    if fullname=="" or password=="" or address=="" or email=="" or contact=="" or remark=="":
        message.showinfo("Prompt", "Empty record not allowed, please fill the form!")
    else:
        message.showwarning("Alert", "Your record has been submitted successfully!")
        return
    dd.con
    dd.cur
    try:
        dd.cur.execute('''insert into users(fullname, password, address, email, contact, remark) values(?,?,?,?,?,?)''',
                       (fullname, password, address, email, contact, remark))
        dd.con.commit()
        message.showinfo("Alert", "Your record has been submitted successfully!")
        show()
    except: sql.IntegrityError
    message.showerror("Error","Email already exists!")



ify = Tk()
ify.geometry("400x600+500+0")
ify.resizable(0,0)
ify.title("Registration Page")
ify.configure(background="#ffaaff")

lbl=Label(ify, text="Registration Area", bg="#faf",
         fg="black",font=("sanserif", 20, "bold"), underline=5)
lbl.pack(side="top")
lbl1=Label(ify, text="Full Name:",background="#faf", fg="black",
             font=("sanserif", 14))
lbl1.pack()
ent1=Entry(ify, width=50, relief="flat")
ent1.pack()

lblp=Label(ify, text="Password:",background="#faf", fg="black",
             font=("sanserif", 14))
lblp.pack()
entp=Entry(ify, width=50, relief="flat", show="*")
entp.pack()

lbl2=Label(ify, text="Address:",background="#faf", fg="black",
             font=("sanserif", 14))
lbl2.pack()
ent2=Entry(ify, width=50, relief="flat")
ent2.pack()

lbl3=Label(ify, text="Email:",background="#faf", fg="black",
             font=("sanserif", 14))
lbl3.pack()
ent3=Entry(ify, width=50, relief="flat")
ent3.pack()

lbl4=Label(ify, text="Phone Number:",background="#faf", fg="black",
             font=("sanserif", 14))
lbl4.pack()
ent4=Entry(ify, width=50, relief="flat")
ent4.pack()

lbl5=Label(ify, text="Remark:",background="#faf", fg="black",
             font=("sanserif", 14))
lbl5.pack()
text=Text(ify, width=40, height=10, relief="flat")
text.pack()

btn=Button(ify, text="Sign Up", width=20, fg="white", bg="black", command=reg)
btn.pack(pady=20)

fr=Frame(ify)
btn=Button(fr,text="already have an account sign in", bg="#faf", fg="#fff", relief="flat", command=login)
btn.grid(row=0, column=0,)
fr.pack()

ify.mainloop()

