import pyautogui as py
import sys
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from interrruptibleSleep import interruptible_sleep  # Ensure this module is in your folder

# Tkinter window setup
root = tk.Tk()
root.title("Automation Tool")
root.geometry("600x400")

# Text widget for logs (scrollable)
log_output = ScrolledText(root, wrap="word", height=10, font=("Consolas", 10))
log_output.pack(padx=10, pady=10, fill="both", expand=True)

# Custom stdout class to mirror print to both terminal and GUI
class DualOutput:
    def __init__(self, text_widget):
        self.text_widget = text_widget
        self.console = sys.stdout

    def write(self, message):
        self.console.write(message)  # Write to terminal
        self.text_widget.insert(tk.END, message)
        self.text_widget.see(tk.END)  # Auto-scroll to bottom

    def flush(self):
        self.console.flush()

# Redirect print output to both console and GUI
sys.stdout = DualOutput(log_output)

# GUI popup
def show_popup():
    popup = tk.Toplevel(root)
    popup.title("Popup Window")
    popup.geometry("300x150")
    popup.transient(root)
    popup.grab_set()
    tk.Label(popup, text="This is a pop-up!", font=("Arial", 12)).pack(pady=20)
    tk.Button(popup, text="Close", command=popup.destroy).pack()

# Your automation logic
def run(words):
    key = "esc"
    print("Waiting for you to get to the required screen...\nPress ESC to quit.")

    if interruptible_sleep(10, key, check_interval=0.1):
        print("Interrupted.")
        return

    for word in words.split():
        print(f"Typing: {word}")
        py.typewrite(word)
        if interruptible_sleep(1, key): 
            print("Interrupted during typing.")
            return
        py.press("enter")
        if interruptible_sleep(12, key): 
            print("Interrupted after enter.")
            return

# Button click to start automation
def on_run():
    sample_text = "Hello world example search terms"
    run(sample_text)

# Buttons
tk.Button(root, text="Show Popup", command=show_popup).pack(pady=5)
tk.Button(root, text="Run Automation", command=on_run).pack(pady=5)

# Run the GUI
root.mainloop()
