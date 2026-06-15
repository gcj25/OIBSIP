# ─────────────────────────────────────────
# NOVA – Simple Voice Assistant
# ─────────────────────────────────────────

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import requests
import sys
from dotenv import load_dotenv
import os

load_dotenv()

# ── Speak function ──
def speak(text):
    print(f"Assistant: {text}")
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

# ── Listen function ──
def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.dynamic_energy_threshold = True
    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=0.2)
        try:
            audio = r.listen(source, timeout=8, phrase_time_limit=6)
            query = r.recognize_google(audio, language='en-in')
            print(f"You: {query}")
            return query.lower()
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""
        except sr.UnknownValueError:
            print("Could not understand.")
            return ""
        except sr.RequestError:
            speak("Network error. Please check your connection.")
            return ""

# ── Tell current time ──
def tell_time():
    time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The current time is {time}")

# ── Tell current date ──
def tell_date():
    date = datetime.datetime.now().strftime("%A, %d %B %Y")
    speak(f"Today is {date}")

# ── Search Wikipedia ──
def search_wikipedia(query):
    speak("Searching Wikipedia...")
    try:
        wikipedia.set_lang("en")
        result = wikipedia.summary(query, sentences=2, auto_suggest=False)
        speak(result)
    except wikipedia.exceptions.DisambiguationError as e:
        speak("Too many results found. Please be more specific.")
    except wikipedia.exceptions.PageError:
        speak("No Wikipedia page found for that topic.")
    except Exception:
        speak(f"Let me search Google for {query} instead.")
        webbrowser.open(f"https://www.google.com/search?q={query}")

# ── Search Google ──
def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

# ── Open YouTube ──
def open_youtube(query):
    speak(f"Opening YouTube for {query}")
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

# ── Get Weather ──
def get_weather(city):
    API_KEY = os.getenv("API_KEY")  
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        res = requests.get(url).json()
        if res["cod"] == 200:
            temp = res["main"]["temp"]
            condition = res["weather"][0]["description"]
            speak(f"The weather in {city} is {condition} with a temperature of {temp} degrees Celsius.")
        else:
            speak("City not found. Please try again.")
    except:
        speak("Could not fetch weather. Check your internet or API key.")

# ── Greet user on startup ──
def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning! I am VoiceAssist. How can I help you?")
    elif hour < 18:
        speak("Good afternoon! I am VoiceAssist. How can I help you?")
    else:
        speak("Good evening! I am VoiceAssist. How can I help you?")

# ── Process commands ──
def process(query):
    if not query:
        return

    # Exit — always check first
    if any(w in query for w in ["bye", "exit", "quit", "goodbye", "stop"]):
        speak("Goodbye! Have a great day!")
        sys.exit()

    # Exit — check first to avoid conflicts
    if any(w in query for w in ["bye", "exit", "quit", "goodbye"]):
        speak("Goodbye! Have a great day!")
        sys.exit()

    # YouTube — check before google/search
    elif any(w in query for w in ["youtube", "you tube", "utube", "u tube"]):
        speak("What should I search on YouTube?")
        search = listen()
        if search:
            open_youtube(search)

    # Open websites
    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open github" in query:
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")

    # Google search
    elif any(w in query for w in ["search", "google", "look up", "find"]):
        speak("What should I search?")
        search = listen()
        if search:
            search_google(search)

    # Greeting
    elif any(w in query for w in ["hello", "hi", "hey"]):
        speak("Hello! How can I help you?")

    # Time
    elif "time" in query:
        tell_time()

    # Date
    elif "date" in query or "day" in query:
        tell_date()

    # Weather
    elif "weather" in query:
        speak("Which city?")
        city = listen()
        if city:
            get_weather(city)

    # Wikipedia
    elif any(w in query for w in ["who is", "what is", "tell me about", "tell me", "explain", "describe"]):
        topic = query
        for w in ["who is", "what is", "tell me about", "tell me", "explain", "describe"]:
            topic = topic.replace(w, "")
        search_wikipedia(topic.strip())

    # Joke
    elif "joke" in query:
        speak("Why do programmers prefer dark mode? Because light attracts bugs!")

    else:
        # Default: just Google it
        speak(f"Let me search that for you.")
        search_google(query)

# ── Main Loop ──
if __name__ == "__main__":
    greet()
    while True:
        query = listen()
        if not query:
            # If mic didn't catch anything, allow typing
            query = input("Type command (or press Enter to listen again): ").lower().strip()
        process(query)