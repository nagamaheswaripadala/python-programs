from tkinter import*
from tkinter.filedialog import askopenfilename
def open_file():
    file=askopenfilename()
    if file:
        text.delete("1.0",tk.END)
        text.insert("tk.END",open(file).read())
    a=Tk()
    a.geometry("500x500")
    b=Button(a,text="open",command=openfile).pack()
    text=Text(a)
    text.pack()
    a.mainloop()    
