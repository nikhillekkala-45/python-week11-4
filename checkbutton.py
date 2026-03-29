from tkinter import *
root=Tk()
root.title('Example of Checkbutton')
root.geometry('350x300')
def check_toggle():
    print(f'option 1:{var1.get()},option 2:{var2.get()}')
var1=IntVar(value=0)
var2=IntVar(value=0)
Checkbutton1=Checkbutton(root,text='option 1',variable=var1,onvalue=1,offvalue=0,command=check_toggle)
Checkbutton1.pack()
Checkbutton2=Checkbutton(root,text='option 2',variable=var2,onvalue=1,offvalue=0,command=check_toggle)
Checkbutton2.pack()
root.mainloop()
