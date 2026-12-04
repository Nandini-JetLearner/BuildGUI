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

def show():
    if Year.get()=="":
        print("Enter year")
    try:
        fetch_year=int(Year.get())
        window=Toplevel(root)
        window.title("CALENDAR")
        window.geometry("900x750")
        window.configure(bg="orange")
        year_label=Label(window,text=str(fetch_year),font=("Times New Roman",32,"bold"))
        year_label.pack(pady=20)
        months=["January","February","March","April","May","June","July","August","September","October","November","December"]
        days=["Mo","Tu","We","Th","Fr","Sa","Su"]
        for month in range (1,13):
            month_frame=Frame(window,padx=10,pady=10)
            month_frame.place(x=20+((month-1)%3)*295,y=110+((month-1)//3)*155,width=270,height=160)
            month_label=Label(month_frame,text=months[month-1])
            month_label.grid(row=0,column=0,columnspan=15,pady=2)
            for i in range(7):
                day_label=Label(month_frame,text=days[i],width=4)
                day_label.grid(row=1,column=i)
            month_days= calendar.monthcalendar(fetch_year,month)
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

def exit():
    root.destroy()

Button(root,text="Show Calendar",bg="light pink",command=show).pack(pady=10)
Button(root,text="Exit",bg="light blue",command=exit).pack(pady=5)

root.mainloop()