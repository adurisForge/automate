from vosk import Model, KaldiRecognizer
import pyaudio

#model = Model(r"C:\Users\USER\Videos\IMPORTANT VIDEOS\____AI BOT_____\vosk-model-en-us-0.22")#absolutePath
model = Model(r"C:\Users\USER\Videos\IMPORTANT VIDEOS\____AI BOT_____\vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model,16000)

mic = pyaudio.PyAudio()
stream = mic.open(format = pyaudio.paInt16, channels=1,rate=16000,input=True,frames_per_buffer=8000)
stream.start_stream()

while True:
    print("I am Listening")
    data = stream.read(4500,exception_on_overflow=False)
    #time.sleep(3)
    if recognizer.AcceptWaveform(data):
        text = recognizer.Result()
        reqtext = text[14:-3]
        print(reqtext)
