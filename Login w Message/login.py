from tkinter import*
from tkinter import messagebox

root = Tk()
root.title("Secure Login")
root.geometry("300x300")

Label(root, text="Username:").pack(pady=10)
username_entry = Entry(root, width=20)
username_entry.pack(pady=10)

Label(root, text="Password:").pack(pady=10)
password_entry = Entry(root, width=20, show = '*')
password_entry.pack(pady=10)

def login():
    username = username_entry.get()
    password = password_entry.get()
    if username=="" or password=="":    
        messagebox.showerror("Fill out all fields", "Fields Cannot Be Empty.")
    else:
        messagebox.showinfo("You are logged in", "Login Succesful!")

login_btn = Button(root,text="Login",bg="lightgreen",width=10, command = login)
login_btn.pack(pady=10)

root.mainloop()