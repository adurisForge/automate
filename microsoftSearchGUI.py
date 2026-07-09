import tkinter as tk
from tkinter import filedialog, messagebox
import os

# Your custom modules
import readDOC
import readPDF
import readTEXT
from microsoftautosearch import run

file_path = ""

def select_file():
    global file_path
    file_path = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
            ("Text files", "*.txt"),
            ("Word files", "*.doc *.docx"),
            ("PDF files", "*.pdf")
        ]
    )
    if file_path:
        file_label.config(text=f"Selected File:\n{file_path}")
    else:
        file_label.config(text="No file selected")

def logic():
    global file_path
    if not file_path:
        messagebox.showerror("Error", "No file selected.")
        return

    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext == '.txt':
            words = readTEXT.extractText(file_path)
        elif ext == '.pdf':
            words = readPDF.pypdf(file_path)
        elif ext == '.docx':
            words = readDOC.tract(file_path)
        else:
            messagebox.showerror("Unsupported File", "Only .txt, .pdf, and .docx files are supported.")
            return
    except Exception as e:
        messagebox.showerror("Error Reading File", str(e))
        return

    try:
        run(words)
    except Exception as e:
        messagebox.showerror("Search Error", f"An error occurred during the search:\n{str(e)}")



# Main GUI setup
root = tk.Tk()
root.title("File Input & Search Tool")
root.geometry("500x300")

btn_width, btn_height = 20, 2

select_button = tk.Button(root, text="Select File", command=select_file, width=btn_width, height=btn_height)
select_button.pack(pady=10)

start_button = tk.Button(root, text="Start Search", command=logic, width=btn_width, height=btn_height)
start_button.pack(pady=10)

file_label = tk.Label(root, text="No file selected", wraplength=480, justify="center")
file_label.pack(pady=10)



root.mainloop()
