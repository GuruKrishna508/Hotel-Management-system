from tkinter import *
root=Tk()
canvas_width=800
canvas_height=400

root.geometry(f"{canvas_width}x{canvas_height}")
can_wid=Canvas(root,width=canvas_width,height=canvas_height)
can_wid.pack()
can_wid.create_line(0,0,800,400,fill="red")
can_wid.create_line(0,400,800,0,fill="red")
can_wid.create_rectangle(3,5,700,300)
can_wid.create_text(200,200,text=("Python"))
can_wid.create_oval(344,233,244,455)
root.mainloop()