import speech_recognition as sr
import os
import webbrowser
import pyttsx3
import MusicLibrary
import requests
import time
from difflib import get_close_matches
from aiclient import ask_ai   

def speak(text):
    engine = pyttsx3.init('sapi5')  
    engine.say(text)
    engine.runAndWait()

newsapi = os.getenv("NEWS_API_KEY")
if not newsapi:
    raise ValueError("NEWS_API_KEY not found in environment. Please set it before running.")

# Dictionary for web commands
web_commands = {
    "open google": "https://www.google.com",
    "open facebook": "https://www.facebook.com",
    "open youtube": "https://www.youtube.com",
    "open linkedin": "https://www.linkedin.com",
    "open chess": "https://www.chess.com/home",
    "open chatgpt": "https://chat.openai.com/"
}

def ProcessCommand(c):
    c = c.lower().strip()
    
    # Web commands
    if c in web_commands:
        webbrowser.open(web_commands[c])

    # Music commands 
    elif c.startswith("play"):
        song_query = c.replace("play", "", 1).strip().lower()
        all_songs = MusicLibrary.Music.keys()
        match = get_close_matches(song_query, all_songs, n=1, cutoff=0.5)
        if match:
            link = MusicLibrary.Music[match[0]]
            speak(f"Playing {match[0]}")
            webbrowser.open(link)
        else:
            speak(f"Sorry, I couldn't find the song {song_query}")
    
    # News commands 
    elif "news" in c:
        try:
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
            data = r.json()
            titles = [article["title"] for article in data.get("articles", [])]
            if not titles:
                speak("Sorry, I couldn't fetch any news at the moment.")
                return
            print("\nLatest News Headlines:")
            for i, t in enumerate(titles[:5], start=1):
                print(f"{i}. {t}")         
                speak(f"Headline {i}: {t}")
                if i < 5:
                    speak("Next headline")
        except Exception as e:
            print(f"News API error: {e}")
            speak("I am unable to fetch news right now.")

    # Exit command
    elif c in ["exit", "quit", "stop"]:
        speak("Shutting down. Goodbye Boss.")
        print("Friday terminated by user.")
        exit()

    # Unknown command -> AI fallback
    else:
        ai_response = ask_ai(c)    
        speak(ai_response)


if __name__ == "__main__":
    speak("Initializing Friday... Hello Boss, How may I help you")

    recognizer = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for 'Friday'...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=5)

            try:
                word = recognizer.recognize_google(audio)
                print(f"Recognized: {word}")
            except sr.UnknownValueError:
                continue  
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
                continue
            
            if "friday" in word.lower():
                speak("Yea")  
                time.sleep(0.2)  

                
                try:
                    with sr.Microphone() as source:
                        print("Friday Active. Listening for command...")
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
                    command = recognizer.recognize_google(audio)
                    print(f"Command received: {command}")
                    ProcessCommand(command)
                except sr.UnknownValueError:
                    speak("I didn't catch that, please repeat.")
                except sr.RequestError as e:
                    print(f"Google Speech Recognition error: {e}")
                    speak("I am having trouble understanding you right now.")
                except Exception as e:
                    print(f"Unexpected error: {e}")
                    speak("Something went wrong while processing your command.")

        except sr.WaitTimeoutError:
            
            continue
        except Exception as e:
            print(f"Error in main loop: {e}")
 