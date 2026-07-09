import pyautogui as py
import time
from os import system

def click_on_button():
    system("cls")
    button_location = None
    print("searching for button...")
    while button_location is None:
        try:
            button_location = py.locateOnScreen("picture.png",0.9,confidence=0.9)
            time.sleep(1)
        except: click_on_button()

    print("button found.", end =" ")
    button_location_Center = py.center(button_location)
    print(button_location_Center)
    py.click(button_location_Center)
    print("It is done. Exiting")
    time.sleep(7)
    exit()

textw = "Enter the Password:"
while True:
    secure = py.password(text=textw,title="PASSWORD ENTRY",default="",mask="*")
    if secure == "PASSWORD":
        print("Welcome Master...")
        click_on_button()
    else: textw = "Incorrect Password. Try Again!!!"
    
#notes/observation: it works speedily and perfectly if the picture chosen covers text fully
#when confidence=0.9 is added, it makes it work wonders i.e work for icons likewise