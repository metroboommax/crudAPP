from tkinter import*
signin = Tk()
signin.geometry("400x300+300+0")
signin.configure(bg="#faf")
signin.title("Sign In Area")
signin.resizable(0,0)

lbl=Label(signin, text="Sign-in Area", underline=5, font=("sanserif", 20, "bold"), bg="#faf", fg="black")
lbl.grid(row=0,column=1)

lbl1=Label(signin, text="Username:", font="sanserif,14", bg="#faf", fg="black")
lbl1.grid(row=1, column=0)

ent=Entry(signin, width=30, relief="flat")
ent.grid(row=1, column=1)

lbl2=Label(signin, text="Password:", font="sanserif,14", bg="#faf", fg="black")
lbl2.grid(row=2, column=0)

ent1=Entry(signin, width=30, relief="flat")
ent1.grid(row=2, column=1)

btn=Button(signin,text="Login", width=20, bg="#000", fg="#fff")
btn.grid(row=3, column=1, pady=20)



signin.mainloop()