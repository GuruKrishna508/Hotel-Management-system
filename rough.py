from tkinter import *
from PIL import Image, ImageTk
import tkinter.messagebox as msg

sum = 0
root = Tk()

# Creating IntVar for each item
b1_var = IntVar()
b2_var = IntVar()
b3_var = IntVar()
b4_var = IntVar()
b5_var = IntVar()
b6_var = IntVar()

# Function to display the menu and checkboxes
def dispmenu():
    # Clear previous widgets
    for widget in frame_menu.winfo_children():
        widget.destroy()

    # Create checkboxes for the menu items
    Checkbutton(frame_menu, text="IDLEE(20)", variable=b1_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="IDLEE-VADA(30)", variable=b2_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="RAVA-IDLEE(30)", variable=b3_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="PULAV(30)", variable=b4_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="MASALA DOSA(45)", variable=b5_var, onvalue=1, offvalue=0).pack(anchor="w")
    Checkbutton(frame_menu, text="SET DOSA(30)", variable=b6_var, onvalue=1, offvalue=0).pack(anchor="w")

    # Button to place order
    Button(frame_menu, text="Place Order", bg="red", fg="white", command=msgb).pack()

# Function to calculate total and show a message box
def msgb():
    global sum
    sum = 0  # Reset sum each time a new order is placed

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

    # Display the total in a message box
    msg.showinfo("Total", f"Total Order Amount: ₹{sum}")

# Set up the main window
root.title("Canteen Management System")
root.geometry("900x450")
root.maxsize(1200, 900)

# Image
img = Image.open("TKINTER/tmg2.png")
img1 = img.resize((350, 900))
nimg = ImageTk.PhotoImage(img1)
himg = Label(image=nimg, anchor="w")
himg.pack(side=LEFT, fill="y")

# Documentation/Title Label
f1 = Frame(root, borderwidth=6, bg="red")
a = Label(f1, text="CANTEEN", font=("Goudy Stout", 32, "bold"))
f1.pack()
a.pack()

# Welcome message box
msg.showinfo("WELCOME TO CANTEEN")

# Frame for menu
frame_menu = Frame(root)
frame_menu.pack(side=LEFT, padx=20, pady=20)

# Button to show the menu
b1 = Button(root, text="Menu", bg="blue", fg="white", command=dispmenu)
b1.pack(side=LEFT, padx=20)

# Start the main event loop
root.mainloop()
