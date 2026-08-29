import speech_recognition as sr
import pyttsx3
import os
import subprocess
import datetime
import random
import requests

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    print("Hello I am your voice assistant. How can I help you today?", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()


    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        try:
            audio=recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            print("Processing your command...")
            return command.lower()
        except sr.UnknownValueError:
            print("Sorry, I could not understand your command.")
            return None
        except sr.RequestError:
            print("Sorry, there was an error with the speech recognition service.")
            return None
        except:
            return None
def tell_time():
    now = datetime.datetime.now()
    current_time = now.strftime("%H:%M:%S")
    speak(f"The current time is {current_time}")

def tell_weather():
    city=input("Enter your city: ")

    try:

        url=f"https://wttr.in/{city}?format=3"
        weather =requests.get(url).text
        speak   (weather)

    except:
        speak("unable to get the weather information")

def open_chrome():
    chrome=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if os.path.exists(chrome):
        subprocess.Popen([chrome])
        speak("Opening Google Chrome")
    else:
        speak("Google Chrome is not installed on this system")

def open_notepad():
    notepad=r"C:Windows\System32\notepad.exe"
    if os.path.exists(notepad):
        subprocess.Popen([notepad])
        speak("Opening Notepad.")
    else:
        speak("Notepais not available on this system. ")

def play_music():
    music_dir=r"C:\Users\kashif.yaqoob\Desktop\Sarims Python\assistant"
    if os.path.exists(music_dir):
        songs = [song for song in os.listdir(music_dir) if song.endswith((".mp3", ".wav"))]

        if songs:
            song=random.choice(songs)
            song_path = os.path.join(music_dir, song)
            os.startfile(song_path)
            speak(f"Playing {song}.")
        else:
            speak("No music files found in the directory.")
    else:
        speak("Music directory does not exist.")

def shutdown():
    speak("do you really wnt to shutdown your computer?PLease say yes or no.")

    ans = listen()
    if ans and "yes" in ans:
        os.system("shutdown /s /t 1")
    else:
        speak("shutdown cancelled.")



    speak("hello! I am your voice assistant. How can Ihelp you today?")

while True:
    command = listen()
    if command:
        if "time" in command:
            tell_time()
        elif "weather" in command:
            tell_weather()
        elif "open chrome" in command:
            open_chrome()
        elif "open notepad" in command:
            open_notepad()
        elif "play music" in command:
            play_music()
        elif "shutdown" in command:
            shutdown()
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        else:
            speak("Sorry, I didn't understand that command.")
            