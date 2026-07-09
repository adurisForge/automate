import pyautogui as py
import time
def getScreen_size():
    xscreen,yscreen = Screen_size = py.size()
    print("The width of your device screen is",xscreen,"pixels while the height of the screen is",yscreen,"pixels")
    return Screen_size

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

#getScreen_size()
# getPosition()

# moving your mouse
'''time.sleep(2)
moveTo = py.moveTo(100,100,3) # the mouse will locate this co-ordinate and move there within the specified seconds.
time.sleep(2)
move = py.move(100,100,3) # the mouse will move relatively to its position i.e this coordinate is added to its position
time.sleep(2)
moveRel = py.moveRel(100,100,3)# the mouse will move relatively to its position i.e this coordinate is added to its position'''

# vs code run botton position
''' in this laptop, on vscode, to run a program the pixel coordinate is Point(x=1236, y=65),Point(x=1234, y=66)
#single_click = py.click(1236, 65, 3, 1, button = "left") your code will run forever non-stop unless use fail-safe or another way to stop it.'''

# types of clicks
'''time.sleep(2)
singLeftClick = py.click()
leftClick = py.leftClick()
middleClick = py.middleClick()
singRighClick = py.rightClick()
doubleClick = py.doubleClick()
tripleClick = py.tripleClick()
clickexpand = py.click(0,0,2,2,button = "left")
clickexpand2 = py.click(0,0,2,2,button = "right")
pictureclick = py.click("picture.png") # will look for the picture with that name and click it.
'''

#scrolling
#scroll = py.scroll(500) # upward scroll

# mouseup and down and its practical in drawing straight line
# this two does not work relatively, they locate the specified location
'''#getPosition()
py.click(854,750,1,0,button = "left") # this will click on paint on this pc
#time.sleep(5)
py.mouseDown(300,400,button = "left") # this presses down the left button on the specified co-ordinate
py.moveTo(800,400,3) # this moves the mouse steadily for 3 seconds to the specified co-ordinate
py.mouseUp() # this releases the left button(at the specified co-ordinate if mentioned else at the present co-ordinate)
py.moveTo(1000,400,3)'''

# dragRel and its practical
# dragRel works relatively and is a combo of mouse down and mouseup in a simplified way.
# draw a spiral square drawing

#py.click(854,750,1,0,button = "left") # this will click on paint on the taskbar, however, paint could be unpinned or another app could be unpinned and this will affect the position of paint

# hot keys e.g ctrl c, ctrl v etc

def winSearch():
    py.hotkey("win","s")
    time.sleep(7)
    py.typewrite("paint",1)
    time.sleep(3)
    py.press("enter")
def copy():
    py.hotkey("ctrl","c")
def paste():
    py.hotkey("ctrl","v")
def pyScreenshot():
    py.screenshot(input("Enter the Screenshot name")+".png")

winSearch()
distance = 300
time.sleep(10)
x,y = 1236, 150
xh,yh = x/2,y/2
dish = distance/2
py.moveTo(xh-dish,y)
time.sleep(7)
while distance > 0:
    py.dragRel(distance,0,1,button = "left")  # horizontal left mouse clicking and dragging movement
    distance = distance - 30 # the space between the spiral box is 30 just visualize it
    py.dragRel(0,distance,1,button = "left") # vertical left mouse clicking and dragging movement
    py.dragRel(-distance,0,1,button = "left") # horizontal left mouse clicking and dragging movement
    distance = distance - 30 # the space between the spiral box is 30 just visualize it
    py.dragRel(0,-distance,1,button = "left") # vertical left mouse clicking and dragging movement

#getPosition()
def screenShot():
    py.hotkey("win","prtsc")
getScreen_size()
'''print(py.KEYBOARD_KEYS)#returns all keyboard keys

pyautogui.press(['left', 'left', 'left']) Or you can set how many presses left: pyautogui.press('left', presses=3)
To add a delay interval in between each press, pass an int or float for the interval keyword argument.

>>> with pyautogui.hold('shift'):
        pyautogui.press(['left', 'left', 'left'])
is equivalent to this code:
>>> pyautogui.keyDown('shift')  # hold down the shift key
>>> pyautogui.press('left')     # press the left arrow key
>>> pyautogui.press('left')     # press the left arrow key
>>> pyautogui.press('left')     # press the left arrow key
>>> pyautogui.keyUp('shift')    # release the shift key

The hotkey() Function
To make pressing hotkeys or keyboard shortcuts convenient, the hotkey() can be passed several key strings which will be pressed down in order, and then released in reverse order. This code:

>>> pyautogui.hotkey('ctrl', 'shift', 'esc')
…is equivalent to this code:

>>> pyautogui.keyDown('ctrl')
>>> pyautogui.keyDown('shift')
>>> pyautogui.keyDown('esc')
>>> pyautogui.keyUp('esc')
>>> pyautogui.keyUp('shift')
>>> pyautogui.keyUp('ctrl')'''