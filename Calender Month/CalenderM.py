from tkinter import*
import calendar
from tkinter import messagebox
root = Tk()
root.title("ENTER YEAR")
root.geometry("300x300")
root.configure(bg="light yellow")

Label(root,text="Calendar",bg="light pink",font=("Arial",15)).pack(pady=10)
Label(root,text="Enter Year:",bg="light yellow").pack(pady=10)
Year=Entry(root,width=20)
Year.pack(pady=5)

Label(root,text="Enter Month:",bg="light yellow").pack(pady=10)
Month=Entry(root,width=20)
Month.pack(pady=5)

months=["January","February","March","April","May","June","July","August","September","October","November","December"]
days=["Mo","Tu","We","Th","Fr","Sa","Su"]

def show():
    if Year.get()=="":
        print("Enter year")
    try:
        fetch_year=int(Year.get())
        window=Toplevel(root)
        window.title("CALENDAR")
        window.geometry("400x400")
        window.configure(bg="blue")
        year_label=Label(window,text=str(fetch_year),font=("Times New Roman",32,"bold"))
        year_label.pack(pady=20)


        month_frame=Frame(window)
        month_frame.pack()
        month_label=Label(month_frame,text=(months[int(Month.get())-1]))
        month_label.grid(row=0,column=0,columnspan=15,pady=2)

        for i in range(7):
            day_label=Label(month_frame,text=days[i],width=4)
            day_label.grid(row=1,column=i)
    
        month_days= calendar.monthcalendar(fetch_year,int(Month.get()))
        for row in range(len(month_days)):
            for i in range(7):
                date = month_days[row][i]
                if date == 0:
                    text=""
                else:
                    text=str(date)
                date_label=Label(month_frame,text=text,font=("Arial",6),width=4)
                date_label.grid(row=row+2,column=i)
    except ValueError:
        messagebox.showerror("Error","Enter a valid year!")

Button(root,text="Show Month",bg="light pink",command=show).pack(pady=10)

root.mainloop()