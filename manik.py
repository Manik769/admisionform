from tkinter import*
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import database_adimissionform
from PIL import Image,ImageTk
def main():
    window=tk.Tk()
    app=Loginpage(window)
    window.mainloop()
class Loginpage():
    def __init__(self,window):
        self.window= window
        self.window.title("Login Form")
        self.window.geometry("300x250")
        self.window.config(bg="dark blue")
        self.window.resizable(False,False)
        username = StringVar()
        password = StringVar()
        message=StringVar()
        combobox=StringVar()
        Label(window,width="300", text="Please enter details below", bg="orange",fg="white").pack()
        Label(window, text="Username * ").place(x=20,y=40)
        Entry(window, textvariable=username).place(x=120,y=42)
        Label(window, text="Password * ").place(x=20,y=80)
        Entry(window, textvariable=password ,show="*").place(x=120,y=82)
        Label(window, text="",textvariable=message).place(x=95,y=180)
        Label(window, text="Role ").place(x=20,y=120)
        combobox=ttk.Combobox(window,textvariable=combobox,values=["adimin","user"])
        combobox.place(x=120,y=120)
        def login():
            uname=username.get()
            pwd=password.get()
            cmp=combobox.get()
            if cmp=="user":
                messagebox.showinfo("user","user success")
                if uname=='' or pwd=='':
                    messagebox.showinfo("user form","please fill the form")
                elif uname=="manik" and pwd=="123":
                    messagebox.showinfo("login","Login success")
                    self.new_window=Toplevel(window)
                    self.app=window2(self.new_window)
                else:
                    messagebox.showinfo("wrong password","Wrong username or password!!!")
            elif cmp=="adimin":
                messagebox.showinfo("adimin"," Adimin success")
                if uname=='' or pwd=='':
                    messagebox.showinfo("user form","please fill the form")
                elif uname=="abcd" and pwd=="1234":
                    messagebox.showinfo("login","Login success")
                    self.new_window=Toplevel(window)
                    self.app=window3(self.new_window)
                else:
                    messagebox.showinfo("wrong password","Wrong username or password!!!")
            else:
                messagebox.showinfo("role","Please fill the role")

        

        tk.Button(window, text="login", width=10, height=1, bg="light pink",command=login).place(x=140,y=150)       
class window2():
    def __init__(self,window):
        def view():
            lb.delete(0,END)
            for row in database_adimissionform.view():
                lb.insert(END,row)
        def search():
            lb.delete(0,END)
            for row in database_adimissionform.search( studentsname=studentsname.get(),fathersname=fathersname.get(),email=email.get(),password=password.get(),gender=gender.get()):
                lb.insert(END,row)
        def submit():
            database_adimissionform.submit(studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get())
            messagebox.showinfo("Submit","Admissionform  submited Successfully")
            lb.delete(0,END)
            lb.insert(END,studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get())
        def get_selected_row(event):
            try:
                global selected_tuple
                index=lb.curselection()[0]
                selected_tuple=lb.get(index)
                studentsname.delete(0,END)
                studentsname.insert(END,selected_tuple[1])
                fathersname.delete(0,END)
                fathersname.insert(END,selected_tuple[2])
                email.delete(0,END)
                email.insert(END,selected_tuple[3])
                password.delete(0,END)
                password.insert(END,selected_tuple[4])
                gender.delete(0,END)
                gender.insert(END,selected_tuple[5])
            except IndexError:
                pass
        def update():
            global selected_tuple
            index=lb.curselection()[0]
            selected_tuple=lb.get(index)
            database_adimissionform.update(selected_tuple[0],studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get())
            messagebox.showinfo("update","updated successfully")
            view()
        self.window=window
        self.window.geometry("1350x750")
        self.window.title("ADMISSION FORM")
        self.window.config(bg="light blue")
        self.ltext=Label(window,text="ADMISSION FORM",font=("Calibri", 14, "bold"), fg="purple", bg="navajo white").place(x=600,y=25)
        self.lframe=Frame(window,bg="light pink",relief=GROOVE,bd=8,width=750,height=600).place(x=320,y=80)
        self.lstudentsname=Label(window,text="Student's Name",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=150)
        self.lfathersname=Label(window,text="Father's Name",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=200)
        self.lgender=Label(window,text="Gender ",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=250)
        self.lemail=Label(window,text="Email ",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=300)
        self.lpassword=Label(window,text="Password",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=350)
        studentsname=StringVar()
        self.Entrystudentsname=Entry(window,textvariable=studentsname,font=("Calibri", 14, "italic"), width=30).place(x=600,y=150)
        fathersname=StringVar()
        self.Entryfathersname=Entry(window,textvariable=fathersname,font=("Calibri", 14, "italic"), width=30).place(x=600,y=200)
        email=StringVar()
        self.Entryemail=Entry(window,textvariable=email,font=("Calibri",14,"italic"), width=30).place(x=600,y=300)
        password=StringVar()
        self.Entrypassword=Entry(window,textvariable=password,font=("Calibri", 14, "italic"), width=30).place(x=600,y=350)
        self.submitbutton=Button(window,text="submit",width=12,command=submit, font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=400,y=400)
        gender=IntVar()
        self.radiobutton=Radiobutton(window,text="Male",value=1,variable=gender).place(x=600,y=250)
        self.radiobutton1=Radiobutton(window,text="Female",value=2,variable=gender).place(x=700,y=250)
        
        self.updatebutton=Button(window,text="update",width=12,command=update, font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=520,y=400)


        lb=Listbox(window,height=10,width=94)
        lb.place(x=420,y=500)
        lb.bind("<<ListboxSelect>>",get_selected_row)
class window3:
    def __init__(self,window):
        def view():
            tree.delete(*tree.get_children())
            for data in database_adimissionform.view():
                tree.insert('', 'end', values=(data))
                tree.bind("<Double-1>",OnDoubleClick)
        def search():
            for data in database_adimissionform.search(studentsname=studentsname.get(),fathersname=fathersname.get(),email=email.get(),password=password.get(),gender=gender.get()):
                tree.insert('', 'end', values=(data))
        def submit():
            database_adimissionform.submit(studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get())
            messagebox.showinfo("Submit","Admissionform  submited Successfully")
            tree.delete(*tree.get_children())
            tree.insert('', 'end', values=(studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get()))
        def OnDoubleClick(self):
            curItem = tree.focus()
            contents = (tree.item(curItem))
            selecteditem = contents['values']
            studentsname.set(selecteditem[1])
            fathersname.set(selecteditem[2])
            email.set(selecteditem[3])
            password.set(selecteditem[4])
            gender.set(selecteditem[5])
        def update():
            curItem = tree.focus()
            contents = (tree.item(curItem))
            selecteditem = contents['values']
            database_adimissionform.update( selecteditem[0],studentsname.get(),fathersname.get(),email.get(),password.get(),gender.get())
            messagebox.showinfo("update","updated successfully")
            view()
        def delete():
            curItem = tree.focus()
            contents = (tree.item(curItem))
            selecteditem = contents['values']
            database_adimissionform.delete(selecteditem[0])
            messagebox.showinfo("delete","deleted successfully")
            view()
        def clear():
            tree.delete(*tree.get_children())
            studentsname.set("")
            fathersname.set("")
            email.set("")
            password.set("")
            gender.set("")
        self.window=window
        self.window.geometry("1350x750")
        self.window.title("ADMISSION FORM")
        self.window.config(bg="purple")
        img=Image.open(r"C:\\Users\\USER\\Downloads\\ws.jpg")
        img=img.resize((500,130))
        self.photo=ImageTk.PhotoImage(img)
        f_lbl=Label(self.window,image=self.photo)
        f_lbl.place(x=40,y=150,width=500,height=300)

        self.ltext=Label(window,text="ADMISSION FORM",font=("Calibri", 14, "bold"), fg="purple", bg="navajo white").place(x=600,y=25)
        self.lframe=Frame(window,bg="pink",relief=GROOVE,bd=8,width=750,height=600).place(x=320,y=80)

        self.lstudentsname=Label(window,text="Student's Name",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=150)
        self.lfathersname=Label(window,text="Father's Name",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=200)

        self.lgender=Label(window,text="Gender ",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=250)

        self.lemail=Label(window,text="Email ",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=300)
        self.lpassword=Label(window,text="Password",font=("Calibri", 14, "bold"), fg="black", bg="navajo white").place(x=420,y=350)
        studentsname=StringVar()

        self.Entrystudentsname=Entry(window,textvariable=studentsname,font=("Calibri", 14, "italic"), width=30).place(x=600,y=150)
        fathersname=StringVar()

        self.Entryfathersname=Entry(window,textvariable=fathersname,font=("Calibri", 14, "italic"), width=30).place(x=600,y=200)
        email=StringVar()

        self.Entryemail=Entry(window,textvariable=email,font=("Calibri",14,"italic"), width=30).place(x=600,y=300)
        password=StringVar()

        self.Entrypassword=Entry(window,textvariable=password,font=("Calibri", 14, "italic"), width=30).place(x=600,y=350)
        self.submitbutton=Button(window,text="submit",width=12,command=submit, font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=400,y=400)

        gender=IntVar()
        self.radiobutton=Radiobutton(window,text="Male",value=1,variable=gender).place(x=600,y=250)
        self.radiobutton1=Radiobutton(window,text="Female",value=2,variable=gender).place(x=700,y=250)

        self.update=Button(window,text="Update",command=update,width=12,font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=550,y=400)
        self.delete=Button(window,text="Delete",command=delete,width=12,font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=680,y=400)
        self.clear=Button(window,text="Clear",command=clear,width=12,font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=820,y=400)
        self.view=Button(window,text="View",command=view,width=12,font=("Calibri", 10, "italic"), fg="black", bg="navajo white", relief=RIDGE, bd=10).place(x=1000,y=400)
        scrollbarx=Scrollbar(window,orient=HORIZONTAL)
        scrollbary=Scrollbar(window,orient=VERTICAL)
        tree=ttk.Treeview(window,columns=("first","last","email","password","gender"),show="headings",yscrollcommand=scrollbary.set, xscrollcommand=scrollbarx.set)
        scrollbary.config(command=tree.yview)
        scrollbary.place(x=380,y=450)
        scrollbarx.config(command=tree.xview)
        scrollbarx.place(x=380,y=400)
        tree.heading("first",text="studentsname")
        tree.heading("last",text="fathersname")
        tree.heading("email",text="email")
        tree.heading("password",text="password")
        tree.heading("gender",text="gender")
        tree.column("first",width=120)
        tree.column("last",width=120)
        tree.column("email",width=120)
        tree.column("password",width=120)
        tree.column("gender",width=120)
        tree.place(x=400,y=450)
        
    
        
if __name__ == "__main__":
    main()        
