from tkinter import*
from tkinter import messagebox
root = Tk()
root.title("Discount App")
root.geometry("400x400")
root.configure(bg="#E57CFF")

Label(root, text="Calculate", font=("Courier",15),bg="#FEFEFE").pack(pady=10)

Label(root, text="Original Price ($):",font=("Consolas",10),bg="#646B74").pack(pady=10)
price=Entry(root,width=20)
price.pack(pady=10)
Label(root, text="Discount (%):",font=("Consolas",10),bg="#A2B0C4").pack(pady=10)
discount=Entry(root,width=20)
discount.pack(pady=10)

Label(root, text="Price Saved ($):",font=("Consolas",10),bg="#77AFFF").pack(pady=10)
saved_entry=Entry(root,width=20) 
saved_entry.pack()
Label(root, text="Final Price ($):",font=("Consolas",10),bg="#77AFFF").pack(pady=10)
final_entry=Entry(root,width=20)
final_entry.pack()

def calculate():
    p=float(price.get())
    d=float(discount.get())
    saved=p*d/100
    finalpay=p-saved    

    saved_entry.delete(0, END)
    saved_entry.insert(0, saved)

    final_entry.delete(0, END)
    final_entry.insert(0, finalpay)
 
Button(root,text="Calculate",bg="#76DFFF",fg="black",command=calculate).pack(pady=10)
root.mainloop()
