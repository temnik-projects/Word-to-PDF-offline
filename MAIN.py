from tkinter import *
import os
import webbrowser
from tkinter import filedialog
import docx2pdf


w = Tk()
w.title('Word to PDF offline')
w.iconbitmap("icon.ico")
w.geometry('300x300')
w.configure(bg='white')
w.resizable(0, 0)
w.columnconfigure([0], weight=1, minsize=50)
w.rowconfigure([0,1,2,3], weight=1, minsize=50)


global path
path = ''

def choice():
    global path
    path = filedialog.askopenfilename(title="Выберите документ Word",filetypes=[("Документы Word", "*.docx")])
    if len(path) < 40:
        l = path.split("/")
        print(l)
        lbl = Label(w, text=f'{'/'.join(l[0:3])}/\n{'/'.join(l[3:])}', font=("Courier New", 10, "bold"),bg='white', fg='#026AB1')
        lbl.grid(column=0, row=2, sticky="nsew")
    else:
        lbl = Label(w, text=f'File selected', font=("Courier New", 10, "bold"),bg='#F5F6F7', fg='#284155')
        lbl.grid(column=0, row=2, sticky="nsew")




def convert(): 
    wc = Tk()
    wc.title('Converting a file')
    wc.iconbitmap("icon.ico")
    wc.geometry('300x300')
    wc.configure(bg='white')
    wc.resizable(0, 0)
    wc.columnconfigure([0], weight=1, minsize=50)
    wc.rowconfigure([0], weight=1, minsize=200)
    wc.rowconfigure([1,2], weight=1, minsize=50) 
    def s1():
        webbrowser.open('https://x.com/Temnik_projecs')
    def OK():
        wc.destroy()
    lbl = Label(wc, text='Converting\na file...\nPlease wait', font=("Courier New", 30, "bold"),bg='white', fg='#026AB1')
    lbl.grid(column=0, row=0, sticky="nsew",rowspan=3)
    wc.update()
    pdf_path = os.path.splitext(path)[0] + ".pdf"
    docx2pdf.convert(path, pdf_path)
    lbl = Label(wc, text='     ', font=("Courier New", 18, "bold"),bg='white', fg='#026AB1')
    lbl.grid(column=0, row=0, sticky="nsew",rowspan=3)
    lbl = Label(wc, text='File\nconverted', font=("Courier New", 35, "bold"),bg='white', fg='#026AB1')
    lbl.grid(column=0, row=0, sticky="nsew")
    btn = Button(wc, text="OK", font=("Courier New", 15, "bold"), width=1, height = 1, command=OK, bg='#026AB1', fg='white', activebackground  = 'white', activeforeground = '#026AB1', padx = 9)  
    btn.grid(column=0, row=1, sticky="nsew", padx = 75, pady = 5)
    lbl = Label(wc, text='X: ', font=("Courier New", 23, "bold"),bg='white', fg='#026AB1')
    lbl.grid(column=0, row=2, sticky="nws")
    btn = Button(wc, text="↪", font=("Courier New", 15, "bold"), width=1, height = 1, command=s1, bg='#026AB1', fg='white', activebackground  = 'white', activeforeground = '#026AB1')  
    btn.grid(column=0, row=2, sticky="ens", padx = 5, pady = 5)
    wc.update()
    wc.mainloop()



lbl = Label(w, text='Word to PDF offline', font=("Courier New", 18, "bold"),bg='white', fg='#026AB1')
lbl.grid(column=0, row=0, sticky="nsew")
btn = Button(w, text="Select file", font=("Courier New", 15, "bold"), width=1, height = 1, command=choice, bg='#026AB1', fg='white', activebackground  = 'white', activeforeground = '#284155', padx = 9)  
btn.grid(column=0, row=1, sticky="nsew", padx = 45, pady = 25)
lbl = Label(w, text=f'{path if path != '' else 'No file selected'}', font=("Courier New", 13, "bold"),bg='white', fg='#026AB1')
lbl.grid(column=0, row=2, sticky="nsew")
btn = Button(w, text="Convert", font=("Courier New", 15, "bold"), width=1, height = 1, command=convert, bg='#026AB1', fg='white', activebackground  = 'white', activeforeground = '#284155', padx = 9)  
btn.grid(column=0, row=3, sticky="nsew", padx = 45, pady = 25)
w.mainloop()
