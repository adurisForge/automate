import pyautogui as py
import time

def tryAgain():
    imageloc = py.locateOnScreen("search.jpg",confidence=0.7)
    time.sleep(5)
    
imageloc = None
while imageloc is None:
    try:
        tryAgain()
    except:
        print("error")
print("I've found one resemblance...")
imageloccenter = py.center(imageloc)
py.click(imageloccenter)
py.typewrite("Done and dusted!!!")