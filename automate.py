def clear():
    from os import system
    from time import sleep
    ask = input('press any key to continue.'.title())
    x = system('cls')
    print('Loading.')
    sleep(1.5)
    x = system('cls')
    print('Loading..')
    sleep(2.0)
    x = system('cls')
    print('Loading...')


def automate():
    import pyautogui as py
    import time
    times = int(input('Enter the number of times the messages should run below:\n'))
    clear()
    delay = int(input('Enter in seconds the time interval between each messages below:\n'))
    clear()
    message =input('Enter the message you want to display below:\n')
    clear()
    print('Your message will be automated in 10 seconds.\nGo to the window you want the message to be sent'.title())
    time.sleep(10)
    
    for i in range(times):
        py.typewrite(message)
        py.press('enter')
    
    sleep(5)
    clear()
    kn = input('do you still want to continue?\nenter "y" for yes. any other thing you enter is no.\n'.title())
    if kn != "Y":
        quit()
    
while True:
    from time import sleep
    automate()
    
    
    