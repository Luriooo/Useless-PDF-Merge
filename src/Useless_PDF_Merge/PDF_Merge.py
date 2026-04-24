from pypdf import PdfWriter
import tkinter as tk
from tkinter import filedialog

class PDFMerge:

    def __init__(self):

        self.root = tk.Tk()
        self.root.geometry("400x250")
        self.root.title("PDF Merge")

        self.label = tk.Label(self.root,text="Select Files to merge!")
        self.button = tk.Button(self.root,text="Select" ,width=10,command=self.merge)

        self.label.pack(padx=20,pady=20)
        self.button.pack(padx=10,pady=10)
        self.root.mainloop()

    def merge(self):
        self.root.filename = list(filedialog.askopenfilenames(initialdir="/", title="Select Files", filetypes=(("PDF files", "*.pdf"),)))
        #self.root.filesave = str(filedialog.asksaveasfilename(initialdir="/", title="Save Files", filetypes=(("PDF files", "*.pdf"),)))
      
        merger = PdfWriter()
        if len(self.root.filename) <= 1:
            tk.messagebox.showinfo(title="Info", message= "Select at least two Files", parent=self.root,icon="warning")
        else:
            for pdf in self.root.filename:
                merger.append(pdf)

            with open(str(filedialog.asksaveasfilename(initialdir="/", title="Save Files", filetypes=(("PDF files", "*.pdf"),))) +".pdf", "wb") as f: 
                merger.write(f)
            merger.close()
            tk.messagebox.showinfo(title="Info", message= "Success!", parent=self.root,icon="info")

PDFMerge()
