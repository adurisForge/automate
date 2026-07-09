import tkinter as tk
from tkinter import messagebox

def show_popup():
    popup = tk.Toplevel(root) #allows popup, similar to tk.Tk()
    popup.title("Popup Window")
    popup.geometry("300x150")
    popup.transient(root)  # Keep popup on top
    popup.grab_set()       # Make it modal

    tk.Label(popup, text="This is a pop-up!", font=("Arial", 12)).pack(pady=20)
    tk.Button(popup, text="Close", command=popup.destroy).pack()

# Main window
root = tk.Tk()
root.title("Main Window")
root.geometry("400x300")

tk.Button(root, text="Open Pop-up", command=show_popup, font=("Arial", 14)).pack(pady=50)

root.mainloop()
