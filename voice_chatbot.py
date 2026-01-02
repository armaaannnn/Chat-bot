from gtts import gTTS
from playsound import playsound
import os
import uuid
import speech_recognition as sr
import datetime
import random
import time

WAKE_WORD = "hey bot"
SESSION_TIMEOUT = 30  # seconds

active_mode = False
last_active_time = 0


def speak(text):
    print("🤖 Bot:", text)
    filename = f"voice_{uuid.uuid4()}.mp3"
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    playsound(filename)
    os.remove(filename)


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return ""

    try:
        text = r.recognize_google(audio)
        print("You:", text)
        return text.lower()
    except:
        return ""


# Data
jokes = [
    "Why do programmers hate nature? Too many bugs.",
    "Why was the computer tired? It needed a reboot.",
    "Why do Java developers wear glasses? They don’t see sharp."
]

motivations = [
    "Keep pushing forward.",
    "Consistency beats talent.",
    "You are doing great, keep coding."
]


speak("Say hey bot to wake me up.")
print("🤖 Bot is sleeping...")

while True:
    heard = listen()

    # AUTO SLEEP CHECK
    if active_mode and (time.time() - last_active_time > SESSION_TIMEOUT):
        active_mode = False
        speak("Going to sleep")
        print("😴 Bot sleeping...\n")
        continue

    if heard == "":
        continue

    # WAKE WORD
    if not active_mode and WAKE_WORD in heard:
        active_mode = True
        last_active_time = time.time()
        speak("I'm awake. You can talk now.")
        continue

    # IGNORE IF SLEEPING
    if not active_mode:
        print("😴 Sleeping... (say hey bot)")
        continue

    # ACTIVE MODE
    last_active_time = time.time()
    command = heard

    if "exit" in command or "quit" in command:
        speak("Goodbye Armaan")
        break

    elif "hello" in command or "hi" in command:
        speak("Hello Armaan. How can I help you?")

    elif "time" in command:
        time_now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The current time is {time_now}")

    elif "date" in command:
        today = datetime.date.today()
        speak(f"Today's date is {today}")

    elif "joke" in command:
        speak(random.choice(jokes))

    elif "motivate" in command:
        speak(random.choice(motivations))

    elif "bored" in command:
        speak("Let's build something cool together")

    elif "go to sleep" in command:
        active_mode = False
        speak("Okay, going to sleep")

    else:
        speak("I didn't understand that")
