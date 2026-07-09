import pyautogui as py  
import time
def getPosition():
    askp = input("How many seconds do you need to get to the required position: ")
    try:
        iaskp = float(askp)
        time.sleep(iaskp)
        xmousepos,ymousepos = mouse_position = py.position()
        print("The x co-ordinates of your mouse is", xmousepos, "pixels while the y co-ordinates is",ymousepos,"pixels")
        return mouse_position
    except:
        print("You need to enter a numeric value".title())
        getPosition() # this works as a recursive function so don't put any line that needs a value in try block outside the try-except block.    

ask = int(input("Enter the number of clicks: "))
print("You have 29 seconds to move to the destination!!!")
time.sleep(29)
clicks = 0
for c in range(ask):
    time.sleep(0.2)
    py.click(946,696)
    clicks+=1
    print(clicks)