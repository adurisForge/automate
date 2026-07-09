import keyboard
import threading
import time

stop_flag = False

def listen_for_esc():
    global stop_flag
    keyboard.wait('esc')
    stop_flag = True

threading.Thread(target=listen_for_esc, daemon=True).start()

while not stop_flag:
    print("Doing something big...")
    time.sleep(2)  # still "blocking", but won't miss keypress
    print("Finished one round.")

print("ESC was pressed! Exiting.")


# Great for long tasks, downloads, or blocking calls
# Immediate reaction as soon as key is pressed