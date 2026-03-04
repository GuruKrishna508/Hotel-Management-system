from tkinter import *
root=Tk()
def guru(event):
    print("Jai Sri Ram")
root.geometry("644x334")
widget=Button(root,text="click me please")
widget.pack()
widget.bind('<Button-1>',guru)

root.mainloop()