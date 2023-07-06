import speech_recognition as ar
import os
import win32com.client


if __name__ == '__main__':
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    print('Enter the word: ')
    s = "Hello I am Jarvis AI"
    speaker.Speak(s)



