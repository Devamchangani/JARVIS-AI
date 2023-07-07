import speech_recognition as sr
import os
import win32com.client
import webbrowser
import openai
import datetime

def say(text):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Speak(text)

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # r.pause_threshold = 1
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            return "Some error Occurred. Sorry from Jarvis"

if __name__ == '__main__':
    print('Enter the word: ')
    # text = "Hello I am Jarvis AI"
    say("Hello I am Jarvis AI")

    while True:
        print("Listening...")
        query = takeCommand()
        sites = [["youtube", "https://www.youtube.com"], ["wikipedia", "https://www.wikipedia.com"], ["google", "https://www.google.com"], ["GFG", "https://www.geeksforgeeks.org/"]]
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                say(f"Opening {site[0]} sir....")
                webbrowser.open(site[1])

        if "open music" in query:
            musicPath = "F:\JARVIS-AI\downfall-21371.mp3"
            os.startfile(musicPath)

        if "the time" in query:
            strfTime = datetime.datetime.now().strftime("%H:%M:%S")
            say(f"Sir the time is: {strfTime}")
        # say(query)



