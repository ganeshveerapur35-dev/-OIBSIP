import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import requests
import os
import smtplib
import time
import threading
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(speak):
    print(f"Assistant: {speak}")
    engine.say(speak)
    engine.runAndWait()

def wish_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning! How can I help you?")
    elif hour < 18:
        speak("Good Afternoon! How can I help you?")
    else:
        speak("Good Evening! How can I help you?")

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language="en-in")
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

def get_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}")

def get_date():
    today = datetime.datetime.now().strftime("%d %B %Y")
    speak(f"Today's date is {today}")

def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except:
        speak("I couldn't find that on Wikipedia.")

def get_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        speak("Weather API key is missing.")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()

    if response.get("cod") != 200:
        speak("City not found.")
        return

    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]
    speak(f"It is {temp} degrees Celsius in {city} with {desc}")

def send_email(to, subject, body):
    try:
        email = EmailMessage()
        email["From"] = os.getenv("EMAIL_ADDRESS")
        email["To"] = to
        email["Subject"] = subject
        email.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("EMAIL_ADDRESS"), os.getenv("EMAIL_PASSWORD"))
            server.send_message(email)

        speak("Email sent successfully.")
    except Exception as e:
        print(e)
        speak("Email sending failed.")

def reminder_worker(minutes):
    time.sleep(minutes * 60)
    speak("Reminder alert! Time is up.")
    
def open_calculator():
    speak("Opening Calculator")
    os.system("calc")
    
def open_notepad():
    speak("Opening Notepad")
    os.system("notepad")

def open_cmd():
    speak("Opening Command Prompt")
    os.system("start cmd")
    
def open_cmd_and_check_python():
    speak("Opening Command Prompt and checking Python version")
    os.system("start cmd /k python --version")

    

# ================= MAIN =================
if __name__ == "__main__":
    wish_user()

    while True:
        command = take_command()

        if "time" in command:
            get_time()

        elif "date" in command:
            get_date()

        elif "wikipedia" in command:
            speak("What should I search?")
            query = take_command()
            if query:
                search_wikipedia(query)

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "weather" in command:
            speak("Which city?")
            city = take_command()
            if city:
                get_weather(city)

        elif "send email" in command:
            to = input("Recipient email: ")
            speak("What is the subject?")
            subject = take_command()
            speak("What should I say?")
            body = take_command()
            send_email(to, subject, body)

        elif "reminder" in command:
            speak("How many minutes?")
            mins_text = take_command()
            try:
                mins = int("".join(filter(str.isdigit, mins_text)))
                threading.Thread(target=reminder_worker, args=(mins,), daemon=True).start()
                speak(f"Reminder set for {mins} minutes.")
            except:
                speak("I couldn't understand the time.")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break
        elif "open calculator" in command or "calculator" in command:
                open_calculator()
                
        elif "open notepad" in command:
           open_notepad()

        elif "open command prompt" in command or "open cmd" in command:
           open_cmd()
    
        elif "check python version" in command:
          open_cmd_and_check_python()
