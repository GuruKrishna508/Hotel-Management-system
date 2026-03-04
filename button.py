from tkinter import *
root=Tk()
root.geometry("655x333")
def hello():
    print("KESHAVA MADHAVA")
f=Frame(root,borderwidth=6,bg="grey",relief=SUNKEN)
f.pack(side=LEFT,anchor="nw")
b1=Button(f,fg="red",text="Print now",command=hello)
b1.pack(side=LEFT)
b2=Button(f,fg="red",text="Print now")
b2.pack(side=LEFT)
b3=Button(f,fg="red",text="Print now")
b3.pack(side=LEFT)
root.mainloop()