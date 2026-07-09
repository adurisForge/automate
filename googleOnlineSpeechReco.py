import speech_recognition as sr
listener = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print('Now You can Say Something...I am listening.....')
        audio = listener.listen(source)
        detect = listener.recognize_google(audio)
        result = detect.lower()
        if 'alexa' in result:
            print(result)
except:
    speak = 'Sorry, I cannot get your command...\n Please try again, make sure you check your internet connection.'
    print(speak)