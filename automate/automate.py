def automate():
    l = []
    lc = 1
    times = int(input('Enter the number of times the messages should run below:\n'))
    delay = int(input('Enter in seconds the time interval between each messages below:\n'))
    nummessage =int(input('Enter the number of messages you want to display below:\n'))
    for i in range(nummessage):
        m =   'Message %d: ' %lc
        n = input(m)
        lc += 1
        l.append(n)
    print('Your messages have been saved.'.title())
    import pyautogui as py
    import time
    for i in range(times):
        py.typewrite(l,delay)
        py.press('enter')

while True:
    automate()
