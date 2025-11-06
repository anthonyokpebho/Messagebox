from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter import filedialog
scr=Tk()

scr.geometry("800x800")
scr.config(bg="orange",)
scr.title("menubar")

menubar=Menu(scr)
file=Menu(menubar,tearoff=0)
menubar.add_cascade(label="File",menu=file)
file.add_command(label="New File",command=None)
file.add_separator()
file.add_command(label="exit",command=scr.destroy)
s=Spinbox(scr,width=20,from_=0,to=13,justify=CENTER,background="yellow")
s.pack(side=LEFT,padx=20,anchor=NW)
print(s.get())

def updateprogressbar ():
    import time
#    b.config(border=10)
    messagebox.showinfo("info","this is info message")
    messagebox.showwarning("warning","This is a warning message")
    messagebox.showerror("error","This is a error message")
    messagebox.showwarning("oops","This is an oops message",icon="question")
    messagebox.askokcancel("okcancel","would you like to see the bill")
    messagebox.askquestion("question","do you like python")
    messagebox.askretrycancel("retrycancel","would you like to retry paying the bill")
    messagebox.askyesno("yesno","was this information helpful")



    while b["value"]<100:
        b["value"]+=1
        time.sleep(0.1)

b=Progressbar(scr,orient=HORIZONTAL,length=100,mode="indeterminate",takefocus=1,value=10)
b.pack()
Button(scr,text="progressbarincresator",command=updateprogressbar).pack(pady=10)

icecream=Frame(scr,relief="raised",border=5)
icecream.pack()
l=Listbox(icecream,width=20,height=10,background="blue",activestyle="underline")
l.insert(1,"strawberry")
l.insert(1,"vanilla")
l.insert(1,"chocolate")
l.insert(1,"strawberry")
l.insert(1,"strawberry")
l.insert(1,"vanilla")
l.insert(1,"chocolate")
l.insert(1,"strawberry")
l.insert(1,"strawberry")
l.insert(1,"vanilla")
l.insert(1,"chocolate")
l.insert(1,"strawberry")
l.insert(1,"strawberry")
l.insert(1,"vanilla")
l.insert(1,"chocolate")
l.insert(1,"strawberry")
l.pack(side="left")
s=Scrollbar(icecream)
s.pack(side=RIGHT,fill="y")
s.config(command=l.yview)
scr.config(menu=menubar)
scr.mainloop()