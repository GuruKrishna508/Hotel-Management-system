from tkinter import *
from PIL import Image, ImageTk
import tkinter.messagebox as msg
import qrcode as qc

sum = 0
root = Tk()

b1_var = IntVar()
b2_var = IntVar()
b3_var = IntVar()
b4_var = IntVar()
b5_var = IntVar()
b6_var = IntVar()
b7_var= IntVar()
b8_var=IntVar()
b9_var=IntVar()

import qrcode

def pay():
    url = "https://onecompiler.com/python/3wnjbppaa"
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')
    img.show()



def dispmenu():
  
    for widget in frame_menu.winfo_children():
        widget.destroy()


    Checkbutton(frame_menu, text="IDLEE(20)", variable=b1_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="IDLEE-VADA(30)", variable=b2_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="RAVA-IDLEE(30)", variable=b3_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="PULAV(30)", variable=b4_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="MASALA DOSA(45)", variable=b5_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="SET DOSA(30)", variable=b6_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="GOBI(50)", variable=b7_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="FRIED RICE(80)", variable=b8_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="JEERA RICE(80)", variable=b9_var, onvalue=1, offvalue=0).pack(anchor="w")
    
    Button(frame_menu, text="Place Order", bg="red", fg="white", command=msgb).pack()


def msgb():
    global sum
    sum = 0  

    if b1_var.get() == 1:
        sum += 20
    if b2_var.get() == 1:
        sum += 30
    if b3_var.get() == 1:
        sum += 30
    if b4_var.get() == 1:
        sum += 30
    if b5_var.get() == 1:
        sum += 45
    if b6_var.get() == 1:
        sum += 30
    if b7_var.get() ==1:
        sum+=50
    if b8_var.get()==1:
        sum+=80
    if b9_var.get()==1:
        sum+=80

    msg.showinfo("Total", f"Total Order Amount: ₹{sum}")

root.title("Canteen Management System")
root.geometry("650x400")
root.maxsize(700, 450)
mymenu=Menu(root)
mymenu.add_command(label="Payment",command=pay)
mymenu.add_command(label="Exit",command=quit)
root.config(menu=mymenu)



# Image
img = Image.open("TKINTER/tmg2.png")
img1 = img.resize((200, 450))
nimg = ImageTk.PhotoImage(img1)
himg = Label(image=nimg, anchor="w")
himg.pack(side=LEFT, fill="y")


f1 = Frame(root, borderwidth=6, bg="red")
a = Label(f1, text="CANTEEN", font=("Goudy Stout", 32, "bold"))
f1.pack()
a.pack()
b=Label(root,text="PURE VEG",fg="green",font=("Arial",28,"bold"))
b.pack()
s="Welcome To Canteen!Kindly place the order"

msg.showinfo("Hello",s)


frame_menu = Frame(root)
frame_menu.pack(side=LEFT, padx=20, pady=20)

b1 = Button(root, text="Menu", bg="blue", fg="white", command=dispmenu)
b1.pack(side=LEFT, padx=20)


root.mainloop()
