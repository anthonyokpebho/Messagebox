from tkinter import *
scr=Tk()
a=600

scr.geometry("1000x1000")
scr.config(background="white")
scr.title("Restuarant")
heading=Label(scr,text="Welcome to Mc Donalds").place(x=a/8,y=a/8)
heading=Label(scr,text="What would you like to order").place(x=a/8,y=120)

icecream=Frame(scr,relief="sunken",border=5)
icecream.pack()
flavours=Listbox(icecream,width=30,height=35,background="indigo",activestyle="dotbox")
flavours.insert(1,"Vanilla")
flavours.insert(1,"Strawberry")
flavours.insert(1,"Rasberry")
flavours.insert(1,"Blueberry")
flavours.insert(1,"Mint")
flavours.insert(1,"Chocolate")
flavours.insert(1,"Chocolatechips")
flavours.insert(1,"Butterscotch")
flavours.insert(1,"Coconut")
flavours.insert(1,"Mango")
flavours.pack(side="left")

scr.mainloop()