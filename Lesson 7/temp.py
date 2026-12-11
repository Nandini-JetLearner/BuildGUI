from tkinter import*
from tkinter import messagebox
root = Tk()
root.title("Temperature Conversion")
root.geometry("400x400")
root.configure(bg="#C9FFFF")

Label(root, text="Convert Celsius to Fahrenheit", font=("Courier",15),bg="#FEFEFE").pack(pady=10)
Label(root, text="Type in your temperature (°C):",font=("Consolas",10),bg="#77AFFF").pack(pady=10)
ctemp=Entry(root,width=20)
ctemp.pack(pady=10)

def convert():
    try:
        c=float(ctemp.get())
        ftemp=c*9/5+32
        message=Label(root,text=int(ftemp), font=("Courier",10))
        message.pack(pady=10)
        root.after(3000,lambda : message.destroy())
    except ValueError:
        messagebox.showerror("Celsius Temperature","Enter a valid temperature.")

Button(root,text="Convert",bg="#A0C6FA",fg="black",command=convert).pack(pady=10)
root.mainloop()