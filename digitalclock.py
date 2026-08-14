import tkinter as tk
from time import strftime

root=tk.Tk()
label=tk.Label(root,font=("seriff",100),bg="Blue",fg="Black")
label.pack(anchor="center")
def time():
    string= strftime("%H:%M:%S")
    label.config(text=string)
    label.after(1000,time)
time()
root.mainloop()    


 