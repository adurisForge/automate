import pyttsx3 as py
engine = py.init()

def talk(message):
     engine.say(message)
     engine.runAndWait()
     return message
 
try:
    import pyjokes
    import pywhatkit
    import speech_recognition as sr
    listener = sr.Recognizer()
    import wikipedia
except:
    text = "SORRY YOU DON'T HAVE A MOBILE CONNECTION TO LOAD SOME ONLINE MODULES AND RESOURCES."
    print(text)
    talk(text)
from os import system
import datetime
from time import sleep
import pyautogui
import re
#for offline speech recognition
from vosk import Model, KaldiRecognizer
import pyaudio

quit_var = 10
def errorMessage():
    print("Sorry, An error occurred.")
    print("Please check your Internet Connectivity.")
    print("If error still persist after a good network connection, contact your developer.")



def voice_speed():
    rate = engine.getProperty('rate') 
    speak = 'My Speaking Rate is',rate
    print(*speak)
    talk(speak)
    clear(1)

def change_voice_speed():
    rate = engine.getProperty('rate')
    ask = input('Enter your preferred speaking rate (speed) in numbers not words below:\n')
    try:
        fask = float(ask)
        engine.setProperty('rate', fask )
        voice_speed()
    except:
        print('Your input "' + ask + '" is not a number.')
        print('Please Try Again.')
        clear(3)
        change_voice_speed()
    

def male_voice():
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    speak = 'now i am talking with a male voice'.title()
    print(speak)
    talk(speak)
    clear(1)

def female_voice():
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    speak = 'now i am talking with a female voice'.title()
    print(speak)
    talk(speak)
    clear(1)

def alexa_code():
    intro = 'I am your Alexa. What can I do for you.'
    print(intro)
    talk(intro)
    print('Please Wait.....')
    with sr.Microphone() as source:
        print('Now You can Say Something...I am listening.....')
        audio = listener.listen(source)
        detect = listener.recognize_google(audio)
        result = detect.lower()
        if 'alexa' in result:
            print(result)
            talk(result)
            return str(result)

def offlineRecognition():
    model = Model(r"C:\Users\USER\Videos\IMPORTANT VIDEOS\____AI BOT_____\vosk-model-small-en-us-0.15")#absolute path of model of your computer
    recognizer = KaldiRecognizer(model,16000)

    mic = pyaudio.PyAudio()
    stream = mic.open(format = pyaudio.paInt16, channels=1,rate=16000,input=True,frames_per_buffer=8000)
    stream.start_stream()
    
    print("I am Listening")
    try:
        data = stream.read(4000,exception_on_overflow=False)
        #time.sleep(3)
        if recognizer.AcceptWaveform(data):
            text = recognizer.Result()
            reqtext = text[14:-3]
            print(reqtext)
            talk(reqtext)
            return str(reqtext)
    except:
        speak = 'Sorry, I cannot get your command...\n Please speak louder.'
        print(speak)
        talk(speak)
        alexa_code()


def clear(num):
    sleep(num)
    try:
        a = system('cls') # for windows
    except:
        a = system('clear')
        
def openApp(required):
    pyautogui.hotkey("win","s")
    pyautogui.typewrite(required,1)
    pyautogui.press("enter")

def welcomegreetings(varname):
    name = 'welcome my amazing developer, master '+varname.title()
    print(name)
    talk(name)
    clear(3)

def options():
    message1 = '    here are somethings you can do on the app master;'.title()
    line1 =  '1. check my speaking rate (voice speed).'.title()
    line2 =  '2. change my speaking rate (voice speed).'.title()
    line3 = '3. change my voice to a male.'.title()
    line4 = '4. change my voice to a female.'.title()
    line5 = '5. say something to me'.title()
    line6 = 'note: if you will be talking to me, ensure you include my name in your command master. My name is alexa.'.upper()
    print(message1,'\n',line1,'\n',line2,'\n',line3,'\n',line4,'\n',line5,'\n',line6)
    ask = input('enter the number in front of the option you want master:').upper()
    try:
        clear(1)
        inask = int(ask)
        if inask == 1:
            voice_speed()
        elif inask == 2:
            change_voice_speed()
        elif inask == 3:
            male_voice()
        elif inask == 4:
            female_voice()
        elif inask == 5:
            run_alexa()
        else:
            speak = 'Your input "' + ask + '" is out of the option range. Please try again.'
            print(speak)
            talk(speak)
            clear(3)
            options()

    except:
        print('\n Your input "' + ask + '" is not a number. Please try again.')
        clear(3)
        options()
        
def automateClick(comWord,x,y):
    genCmd = "Now I am going to "+ comWord + " this window."
    talk(genCmd)
    sleep(1)
    pyautogui.click(x,y)

def screenShot():
    pyautogui.hotkey("win","prtsc")
    sleep(3)
    tal = "Done! Your screenshot have been taken."
    print(tal)
    talk(tal)
    
def automateWhatsappMessages(phoneNo,your_msg,hour,min,wait_time):
    pywhatkit.sendwhatmsg(phoneNo,your_msg,hour,min,wait_time)
    pyautogui.press('enter')
    
def automateOtherappdiffMessages(wait_time,diffbtwMess):
    try:
        asking = "How many different message are you sending? "
        talk(asking)
        numMess = int(input(asking))
        lst,c = [],0
        for i in range(numMess):
            c += 1
            s = input("Message "+ str(c) + ": " )
            lst.append(s)
        for mess in lst:
            pyautogui.typewrite(mess,1)
            pyautogui.press("enter")
            sleep(diffbtwMess)
    except:
        error = "An error occured. please try again and avoid errors. Thank you.".title()
        print(error)
        talk(error)
        automateOtherappdiffMessages(wait_time,diffbtwMess)
    
def automateOtherappmultisameMessages(wait_time,diffbtwMess):
    try:
        asking = "How many times do you want to send the same message? "
        talk(asking)
        numMess = int(input(asking))
        sdd = "Enter the Message: "
        talk(sdd)
        ask = input(sdd)
        for i in range(numMess):
            pyautogui.typewrite(ask,1)
            pyautogui.press("enter")
            sleep(diffbtwMess)
            
    except:
        error = "An error occured. please try again and avoid errors. Thank you.".title()
        print(error)
        talk(error)
        automateOtherappmultisameMessages(wait_time,diffbtwMess)
    
def change_name():
    check = True
    while check:
        with sr.Microphone() as source:
            print('Now You can Say Something...I am listening.....')
            audio = listener.listen(source)
            detect = listener.recognize_google(audio)
            result = detect.lower()
            if 'alexa' in result:
                print(result)
        varname = result
       
        if varname is None or len(varname) < 16:
            message = "An error occured when I tried to get your name. Please try again."
            print(message)
            talk(message)
            change_name()
        else: 
            check = False
    welcomegreetings(varname[16:])
    return varname

def shutdown_nigga():
    talk("It's been nice having you around boss. Have a nice day ahead.")
    pyautogui.hotkey("win","x")
    pyautogui.typewrite("u",1)
    pyautogui.typewrite("u",1)

def run_alexa():
    try:
        command = alexa_code()
    except:
        speak = '''Sorry, I cannot get your command...\n Please try again, make sure you check your internet connection.
        However for the meantime I will use a local speech recognizer, the way this offline module works is less efficient.
        To enjoy the full version please turn on your mobile data or wifi connection.'''
        print(speak)
        talk(speak)
        command = offlineRecognition()
    command = str(command) 
    try:
        if "quit" in command or "stop" in command:
            mess = 'this app will quit now. thanks for using our app.'
            talk(mess)
            print(mess)
            quit_var = 100
            quit()
        elif "shut down" in command or "shutdown" in command or "die" in command or "rest" in command or "rip" in command:
            shutdown_nigga()
        elif "name" in command:
            change_name()
        elif "change speaking rate" in command:
            change_voice_speed()
        elif "speaking rate" in command:
            voice_speed()                                                        
        elif "female voice" in command:
            female_voice()
        elif "male voice" in command:
            male_voice()
        elif 'master' in command:
            speak = 'My master is '+name+'. \n I am forever loyal to you master'
            print(speak)
            talk(speak)
        elif 'how are you' in command:
            speak = 'I am fine, what about you sir.'
            print(speak)
            talk(speak)
        elif 'play' in command:
            decode = command.replace('alexa play','')
            speak = 'I will play' + decode + ' now master.'
            print(speak)
            talk(speak)
            pywhatkit.playonyt(decode)
            
        elif 'time' in command:
            time = datetime.datetime.now().strftime('%I:%M:%S %p')
            print('The Current time is: ' + time + '.')
            talk('The Current time is: ' + time + '.')
        elif 'who is' in command:
            person = command.replace('alexa who is','')
            print('Loading Search on', person + '.....')
            info = wikipedia.summary(person,1)
            print('Loading Search on', person + '.....')
            print(info)
            talk(info)
        elif 'joke' in command:
            joke = pyjokes.get_joke()
            intera = "Your programming joke is being loaded. Please wait a few seconds"
            print(intera)
            talk(intera)
            print("loading...")
            print(joke)
            talk(joke)
        elif 'open' in command:
            decode = re.findall('\S.* open ([a-z ]+)', command
    )
            openApp(decode[0])
        elif 'close' in command:
            automateClick('close',1882, 0)
        elif 'resize' in command:
            automateClick('resize',1807,27)
        elif 'minimise' in command:
            automateClick('minimize',1746,17)
        elif 'spiral box' in command:
            openApp("paint")
            distance = 600
            sleep(10)
            x,y = 1236, 301
            xh,yh = x/2,y/2
            dish = distance/2
            pyautogui.moveTo(xh-dish,y)
            sleep(7)
            var = 40
            while distance > 0:
                pyautogui.dragRel(distance,0,button = "left")  # horizontal left mouse clicking and dragging movement
                distance = distance - var # the space between the spiral box is 30 just visualize it
                pyautogui.dragRel(0,distance,button = "left") # vertical left mouse clicking and dragging movement
                pyautogui.dragRel(-distance,0,button = "left") # horizontal left mouse clicking and dragging movement
                distance = distance - var # the space between the spiral box is 30 just visualize it
                pyautogui.dragRel(0,-distance,button = "left") # vertical left mouse clicking and dragging movement
        elif 'screenshot' in command:
            screenShot()
        elif 'similar message' in command:
            try:
                asl = "Enter two space separated integers. The first one representing the time required to get to the app and the second one representing the time difference between each messages. "
                talk(asl)
                wait_time,diffbtwMess = map(int,input(asl).split())
                automateOtherappmultisameMessages(wait_time,diffbtwMess)
            except:
                error = "Make sure your input contains a pair of space separated integers. Please try again"
                talk(error)
                print(error)
        elif 'different message' in command:
            try:
                asl = "Enter two space separated integers. The first one representing the time required to get to the app and the second one representing the time difference between each messages. "
                talk(asl)
                wait_time,diffbtwMess = map(int,input(asl).split())
                automateOtherappdiffMessages(wait_time,diffbtwMess)
            except:
                error = "Make sure your input contains a pair of space separated integers. Please try again"
                talk(error)
                print(error)
        elif 'whatsapp' in command:
            try:
                automateWhatsappMessages(input("Enter Phone Number: "),input("Enter Your Message: "),int(input("Enter the hours: ")),int(input("Enter the Minutes: ")),int(input("Enter the wait seconds: ")))
            except:
                print("An error occured") 
        
    except:
        if quit_var == 100: quit()
        text = "A POOR DATA CONNECTION ERROR OCCURED. PLEASE TRY AGAIN AND AVOID USING FEATURES THAT REQUIRE MOBILE DATA IF YOU ARE OFFLINE." 
        print(text)
        talk(text)
count = 0
while True:
    count += 1
    if count == 1:
        talk("Hello, what is your name?")
        name = change_name()
        
    #options()
    run_alexa()