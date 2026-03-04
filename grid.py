from tkinter import *
root=Tk()
def ok():
    print("Thank you for the Information")
    #varible.get() is usee tp get the value
    
root.geometry("655x333")
a=Label(root,text="Username")
a.grid()#takes the rows and columns values
b=Label(root,text="password")
b.grid()
uservalue= StringVar()
passvalue= StringVar()
userentry=Entry(root,textvariable=uservalue)
passentry=Entry(root,textvariable=passvalue)
userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)
b1=Button(text="submit",bg="red",command=ok)
b1.grid()
root.mainloop()