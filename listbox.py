from tkinter import *
root=Tk()
root.geometry("655x333")
lbx=Listbox(root)
lbx.pack()
lbx.insert(END,"first item ")
root.mainloop()