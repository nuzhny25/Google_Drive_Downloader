import os
import gdown
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class downloarer_GYI():
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.geometry("500x400")
        self.root.title("Google Drive Downloader")
        self.root.config(bg='pink')

        self.createwidgets()

        self.root.mainloop()

    def createwidgets(self):
        


        self.directorybtn = tk.Button(self.root, text="Pick Folder", command=self.open_directory, bg="pink")
        self.directorybtn.pack(anchor='w')

        self.label = tk.Label(self.root, text="Input URLS one per line", font=("Arial", 12), bg="pink")
        self.label.pack()

        self.texturl = tk.Text(self.root, height=10, width=15, padx=10, pady=5, bg='white', fg="magenta", font=("Arial", 12))
        self.texturl.pack(fill="x")

        self.option = tk.IntVar()
        tk.Radiobutton(self.root, text="Folder(s)", variable=self.option, value=1, bg="pink").pack(anchor='w')
        tk.Radiobutton(self.root, text="File(s)", variable=self.option, value=2, bg="pink").pack(anchor='w')


        self.buttonframe = tk.Frame(self.root, bg="pink")
        self.buttonframe.columnconfigure(0, weight=1)
        self.buttonframe.columnconfigure(1, weight=1)

        self.downloadbtn = tk.Button(self.buttonframe, text="Download", command=self.download, bg="pink")
        self.downloadbtn.grid(row=0,column=0,sticky=tk.W+tk.E)
        self.clearbtn = tk.Button(self.buttonframe, text="Clear", command=self.cleartxt, bg="pink")
        self.clearbtn.grid(row=0,column=1,sticky=tk.W+tk.E)

        self.buttonframe.pack(fill="x")

        
    def open_directory(self):
        self.directory = filedialog.askdirectory(title="Select Directory")
        if not self.directory:
            messagebox.showwarning("Title", "No folder was seleted")

    def cleartxt(self):
        self.texturl.delete(1.0, tk.END)

    def download(self):
        urls = self.texturl.get(1.0, tk.END).strip().split('\n')

        if self.option.get() == 1:
            os.chdir(self.directory)
            for url in urls:
                try:
                    gdown.download_folder(url=url)
                except gdown.FileURLRetrievalError:
                    messagebox.showerror("Title", "Failed to retrieve folder url: make sure access was granted to 'Anyone with the Link'")
        elif self.option.get() == 2:
            os.chdir(self.directory)
            for url in urls:
                try:
                    gdown.download(url=url, fuzzy=True)
                except gdown.FileURLRetrievalError:
                    messagebox.showerror("Title", "Failed to retrieve file url: make sure access was granted to 'Anyone with the Link'")
        else:
            messagebox.showwarning("Title", "Select if you are downloading folders or files")

def main():
    downloarer_GYI()

if __name__ == "__main__":
    main()