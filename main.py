import speech_recognition as sr
import os
import subprocess
import win32com.client
import openai
from config import USER,BOTNAME
from bardapi import BardCookies
import datetime
import pyperclip
import pyautogui
import webbrowser
from time import sleep
import json
import keyboard
# import config

# USERNAME = config('USER')
# BOTNAME = config('BOTNAME')


def say(text):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Speak(text)


def greet_user():
    """Greets the user according to the time"""

    hour = int(datetime.datetime.now().strftime("%H"))
    if (6 <= hour <= 12):
        say(f"Good Morning {USER}")
    elif (12 <= hour <= 16):
        say(f"Good afternoon {USER}")
    elif (16 <= hour <= 19):
        say(f"Good Evening {USER}")
    else:
        say(f"Good Night {USER}")
    say(f"I am {BOTNAME}. How may I assist you?")


# ===========================================================

# Acquiring the essential cookies from GoogleBard through scraping.

def CookieScrapper():
    print("")
    print("*The extraction of essential cookies from GoogleBard has been accomplished successfully.*")
    webbrowser.open("https://bard.google.com")
    sleep(5)
    pyautogui.click(x=1768, y=55)
    sleep(2)
    pyautogui.click(x=1498, y=292)
    sleep(2)
    pyautogui.click(x=1497, y=105)
    sleep(2)
    keyboard.press_and_release('ctrl + w')
    sleep(2)

    data = pyperclip.paste()

    # Point(x=1773, y=64)
    # Point(x=1498, y=292)
    # Point(x=1497, y=105)

    try:
        json_data = json.loads(data)
        print(
            "*The process of loading cookies has been executed without any issues, and the cookies are now successfully integrated into the system.*")
        pass

    except json.JSONDecodeError as e:
        print("*Cookies Loaded Unsuccessfully*")
        print("""*The error has been identified as a result of unsuccessful cookie replication from the Chrome extension, 
which is causing a disruption in the intended functionality.*""")

    SID = "__Secure-1PSID"
    TS = "__Secure-1PSIDTS"
    CC = "__Secure-1PSIDCC"

    try:
        SIDValue = next((item for item in json_data if item["name"] == SID), None)
        TSValue = next((item for item in json_data if item["name"] == TS), None)
        CCValue = next((item for item in json_data if item["name"] == CC), None)

        if SIDValue is not None:
            SIDValue = SIDValue["value"]
        else:
            print(f"{SIDValue} not found in the JSON data.")

        if TSValue is not None:
            TSValue = TSValue["value"]
        else:
            print(f"{TSValue} not found in the JSON data.")

        if CCValue is not None:
            CCValue = CCValue["value"]
        else:
            print(f"{CCValue} not found in the JSON data.")

        cookie_dict = {
            "__Secure-1PSID": SIDValue,
            "__Secure-1PSIDTS": TSValue,
            "__Secure-1PSIDCC": CCValue,
        }

        print("")
        print(f"===> Cookie 1 - {SIDValue}")
        print(f"===> Cookie 2 - {TSValue}")
        print(f"===> Cookie 3 - {CCValue}")
        print("")
        return cookie_dict

    except Exception as e:
        print(e)


# Initiating the text modification function to generate a summarized version of the result text.

def split_and_save_paragraphs(data, filename):
    try:
        paragraphs = data.split('\n\n')
        with open(filename, 'w') as file:
            file.write(data)
        data = paragraphs[:2]
        separator = ', '
        joined_string = separator.join(data)
        return joined_string
    except Exception as e:
        print(e)


# Commencing the main execution phase.

def MainExecution(Question):
    # while True:
        try:
            # Question = input("Enter The Query : ")
            RealQuestion = str(Question)
            results = bard.get_answer(RealQuestion)['content']
            current_datetime = datetime.datetime.now()
            formatted_time = current_datetime.strftime("%H%M%S")
            filenamedate = str(formatted_time) + str(".txt")
            filenamedate = "Chat - BARD" + filenamedate
            
            return(split_and_save_paragraphs(results, filename=filenamedate))

        except Exception as e:
            print(e)

# ===========================================================

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # r.pause_threshold = 1
        audio = r.listen(source)
        try:
            if len(text) == 0:
                pass
            else:
                query = r.recognize_google(audio, language="en-in")
                print(f"User said: {query}")
                new = "F:\\JARVIS-AI\\Speechrecognition.txt"
                with open(new, "w") as file_write:
                    file_write.write(query.lower())
                return query
        except Exception as e:
            return "Some error Occurred. Sorry from Jarvis"


def search_file(starting_directory, target_file_name):
    for root, dirs, files in os.walk(starting_directory):
        if target_file_name in files:
            file_path = os.path.join(root, target_file_name)
            try:
                os.startfile(file_path)
                say(f'Opened {target_file_name}')
                return  # Exit the function if the file is found and opened
            except Exception as e:
                print(f'Error opening {file_path}: {str(e)}')


if __name__ == '__main__':
    
    text = "Hello I am Jarvis AI"

    # todo: Weelcome With Time Line
    greet_user()
    cookie_dict = CookieScrapper()

    # Initializing the GoogleBard Reverse Engineering Program

    try:
        bard = BardCookies(cookie_dict=cookie_dict)
        print("*The verification of cookies has been successfully completed.*")
        print(
            "*All processes have been completed successfully, and you now have the capability to employ Google Bard as a backend model.")
        print("")
    
    except Exception as e:
        print("*The verification of cookies has encountered an issue and has not been successful.*")
        print("*This issue may arise due to the unsuccessful extraction of cookies from the extension.*")
        print(e)


    while True:
        print("Listening...")
        query = takeCommand()
        query = query.lower()

        try:
            File = open("F:\\JARVIS-AI\\Speechrecognition.txt", "r")
            Data = File.read()
            File.close()

            Filehistory = open("F:\\JARVIS-AI\\history.txt", "r")
            datahistory = Filehistory.read()
            Filehistory.close()

            if str(Data) == str(datahistory):
                sleep(0.5)
                pass

            else:
        
        # todo: Open the websites

                words = query.split()
                if len(words) >= 3 and words[2] == "web":
                    website_name = " ".join(words[1:2])
                    say(f"Opening {website_name} sir....")
                    url = f"https://www.{website_name}.com"
                    webbrowser.open(url)

           
        # todo: Add a feature to play a specific song

                elif "open my music" in query:
                    musicPath = "F:\JARVIS-AI\downfall-21371.mp3"
                    os.startfile(musicPath)


        # todo: Show the time

                elif "the time" in query:
                    strfTime = datetime.datetime.now().strftime("%H:%M:%S")
                    say(f"Sir the time is: {strfTime}")


        # todo: Open file

                elif "open file" in query:
                    say("Enter file name...")
                    file_name = input("Enter file name with extension: ")
                    search_directory = ['C:\\', 'D:\\', 'E:\\', 'F:\\']
                    for i in search_directory:
                        search_file(i, file_name)

        # todo: my name

                elif "Your name" in query:
                    say("My name is jarvis")

        # todo: Open Application

                elif len(words) >= 3 and words[2] == "app":
                    app_name = " ".join(words[1:2])
                    try:
                        say(f"Opening {app_name} sir....")
                        subprocess.Popen(['start', f'C:\\Users\\Admin\\Desktop\\{app_name}.lnk'], shell=True)
                    except FileNotFoundError:
                        say(f"not founded {app_name} sir....")
                    except Exception as e:
                        say(f'An error occurred: {str(e)}')



        # todo: Exit

                elif "exit now" in query:
                    say(f"Goodbye,sir....! Have a good day")
                    os._exit(0)
        
        # todo: Bard AI

                else:
                    result = MainExecution(query)
                    say(result)


                Filehistory = open("F:\\JARVIS-AI\\history.txt", "w")
                Filehistory.write(Data)
                Filehistory.close()


        except Exception as e:
            print(e)

        
       