import time
import keyboard
def interruptible_sleep(total_time, key, check_interval=0.1):
    elapsed = 0
    while elapsed < total_time:
        if keyboard.is_pressed(key):
            print(key + " key pressed! Exiting.")
            return True  # Signal to break
        time.sleep(check_interval)
        elapsed += check_interval
    return False