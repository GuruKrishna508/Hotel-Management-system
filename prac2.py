from tkinter import *
root=Tk()
def ram():
    print("Jai sri Ram")
root.geometry("655x333")
mymenu=Menu(root)
mymenu.add_command(label="Om",command=ram)
root.config(menu=mymenu)
submenu=Menu(mymenu)
submenu.add_command(label="RAMRAM",command=quit)

mymenu.add_cascade(label="file",menu=submenu)
root.mainloop()
