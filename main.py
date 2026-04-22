import speech_recognition as sr
import webbrowser
import requests
import pyautogui
import pyjokes
import random
import pywhatkit
from groq import Groq
from speak import speak 
from brain import JarvisBrain
from language import LANGUAGES
import speak as sp
import os
from dotenv import load_dotenv
load_dotenv()
jarvis_songs = [
    "Karan Aujla latest song",
    "BTS Dynamite",
    "Arijit Singh best song",
    "AP Dhillon new song",
    "Diljit Dosanjh hit song",
    "Shreya Ghoshal best song",
    "The Weeknd Blinding Lights",
    "Ed Sheeran Shape of You",
    "Imran Khan Amplifier",
    "Sidhu Moosewala song"
]

def check_user():
    return {"name": "Sir"}

def aiprocess(command):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": command}]
    )
    return response.choices[0].message.content
def processCommand(c,r,current_user):
    print(f"Command received: {c}")
    if "joke" in c.lower():
        a = pyjokes.get_joke()
        speak(a)
        print(a)
    elif "change language" in c.lower():
        speak("What language you want to choose")
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source)
        choice = r.recognize_google(audio)
        for lang, data in LANGUAGES.items():
         if lang in choice:
            sp.set_lang(data["tts"])
            brain.lang = data["prompt"]
            speak(f"Language changed to {lang} sir")
            break

    elif "open google" in c.lower():
        speak("Opening Google Sir")
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook Sir")
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        speak("Opening Youtube Sir")
        webbrowser.open("https://youtube.com")
    elif "open linkdin" in c.lower():
        speak("Opening linkedin Sir")
        webbrowser.open("https://linkedin.com")



    elif c.lower().startswith("play"):
         song = c.lower().replace("play", "").strip()
         if not song or song== "something" in song or song== "anything" in song or song=="a song":
           song = random.choice(jarvis_songs)
           speak(f"playing a good song for you sir{song}")
           pywhatkit.playonyt(song)
         else:
          speak(f"Playing {song} Sir")
         pywhatkit.playonyt(song)
    
    elif "screenshot" in c.lower():
        pyautogui.screenshot("screenshot.png")
        speak("Screenshot taken sir")
    elif "volume up" in c.lower():
        speak("Volume up sir")
        pyautogui.press("volumeup")
    elif "volume down" in c.lower():
        speak("Volume down sir")
        pyautogui.press("volumedown")
    elif "mute" in c.lower():
        pyautogui.press("volumemute")
    elif "news" in c.lower():
     url = "https://newsdata.io/api/1/latest"

     params = {
        "apikey": "pub_c2a841071b1a41bf9ef94533703629a6",
        "country": "in",
        "language": "en"
     }

     news_response = requests.get(url, params=params)

     if news_response.status_code == 200:
        data = news_response.json()

        for article in data.get("results", []):
            speak(article.get("title"))
            print(article.get("title"))

    else:
         output = brain.reply(c)
         if len(output) > 300:
            print("Jarvis:", output)
            speak("Here is what I found sir, check the screen for full details")
         else:
           print("Jarvis:", output)
           speak(output)

if __name__ == "__main__":
    speak("Hi I am Jarvis")
    speak("Activating Jarvis")
    r = sr.Recognizer()
    current_user = check_user()
    brain = JarvisBrain(current_user)
    jarvis_active = False
    print("Say 'Jarvis' to activate")
    while True:
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.3)
                audio = r.listen(source)
            word = r.recognize_google(audio)
            print(f"Heard: {word}")
            if not jarvis_active:
                if "jarvis" in word.lower():
                    speak("Yes sir, how can I help?")
                    jarvis_active = True
            else:
                if "sleep" in word.lower() or "goodbye" in word.lower():
                    speak("Going to sleep sir, say Jarvis to wake me up")
                    jarvis_active = False
                else:
                    processCommand(word, r, current_user)
        except sr.UnknownValueError:
            pass
        except Exception as e:
            print(f"Error: {e}")