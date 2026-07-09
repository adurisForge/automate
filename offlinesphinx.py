import speech_recognition as sr
listener = sr.Recognizer()

with sr.Microphone() as source:
    print('Now You can Say Something...I am listening.....')
    audio = listener.listen(source)
    
try:
    print("Recognizing...")
    detect = listener.recognize_sphinx(audio)
    result = detect.lower()
    #if 'alexa' in result:
    print(result)
except:
    speak = 'Sorry, I cannot get your command...\n Please try again, make sure you check your internet connection.'
    print(speak)
    
    
    
from pocketsphinx import LiveSpeech
speech = LiveSpeech()
print("Say something...")
for words in speech:
    print("words you have spoken",words)