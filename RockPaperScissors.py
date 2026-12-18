from tkinter import*
import random
root = Tk()
root.title("Rock Paper Scissors Game")
root.geometry("800x800")
root.configure(bg="#FFC0F9")

cscore=0
pscore=0
comp=["Rock","Paper","Scissors"]

cchoice=random.choice(comp)
pchoice=""

def rock():
    global pscore
    global cscore
    Label(root, text="Rock",font=("Consolas",10)).pack(pady=10)
    if cchoice=="Rock":
        Label(root, text="Tie!",font=("Consolas",10)).pack(pady=10)
    elif cchoice=="Paper":
        Label(root, text="You Lost.",font=("Consolas",10)).pack(pady=10)
        cscore+=1
    elif cchoice=="Scissors":
        Label(root, text="You won!",font=("Consolas",10)).pack(pady=10)
        pscore+=1


def paper():
    global pscore
    global cscore
    Label(root, text="Paper",font=("Consolas",10)).pack(pady=10)
    if cchoice=="Paper":
        Label(root, text="Tie!",font=("Consolas",10)).pack(pady=10)
    elif cchoice=="Scissors":
        Label(root, text="You Lost.",font=("Consolas",10)).pack(pady=10)
        cscore+=1
    elif cchoice=="Rock":
        Label(root, text="You won!",font=("Consolas",10)).pack(pady=10)
        pscore+=1

def scissors():
    global pscore
    global cscore
    Label(root, text="Scissors",font=("Consolas",10)).pack(pady=10)
    if cchoice=="Scissors":
        Label(root, text="Tie!",font=("Consolas",10)).pack(pady=10)
    elif cchoice=="Rock":
        Label(root, text="You Lost.",font=("Consolas",10)).pack(pady=10)
        cscore+=1
    elif cchoice=="Paper":
        Label(root, text="You won!",font=("Consolas",10)).pack(pady=10)
        pscore+=1

Label(root, text="Rock Paper Scissors", font=("Courier",15),bg="#FEFEFE").pack(pady=10)

Label(root, text="Your Options: ",font=("Consolas",10),bg="#646B74").pack(pady=10)
Rock=Button(root,text="Rock",bg="#9CF1D6", fg="black",command=rock).pack()
Paper=Button(root,text="Paper",bg="#9CF1D6", fg="black",command=paper).pack()
Scissors=Button(root,text="Scissors",bg="#9CF1D6", fg="black",command=scissors).pack()

if Rock:
    pchoice="Rock"

if Paper:
    pchoice="Paper"

if Scissors:
    pchoice="Scissors"

Label(root, text="Your Choice: "+(pchoice),font=("Consolas",10),bg="#CDDEF5").pack(pady=10)
Label(root, text="Computer Choice: "+(cchoice),font=("Consolas",10),bg="#CDDEF5").pack(pady=10)

Label(root, text="Your Score: "+str(pscore),font=("Consolas",10),bg="#CDDEF5").pack(pady=10)
Label(root, text="Computer Score: "+str(cscore),font=("Consolas",10),bg="#CDDEF5").pack(pady=10)

root.mainloop()