import  speech_recognition as sr 
import os
import win32com.client
import webbrowser
import pywhatkit
import datetime
import subprocess
import psutil
import ctypes
import pyautogui
import time
import threading
import frontend
from database import create_database, save_chat, get_recent_chats
from google import genai

#GEMINI API KEY
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("ERROR: GEMINI_API_KEY was not found.")
    client = None
else:
    print("Gemini API key found.")
    client = genai.Client(api_key=GEMINI_API_KEY)
    print("Gemini client created successfully.")

conversation_history = []
# Gemini AI

def ask_gemini(question):
    global conversation_history

    try:
        if client is None:
            return "Gemini AI is not connected."

        # Load recent chats saved in the database
        saved_chats = get_recent_chats(limit=6)

        history_text = ""

        # Add older conversations from database
        for user_msg, atlas_msg in saved_chats:
            history_text += f"User: {user_msg}\n"
            history_text += f"ATLAS: {atlas_msg}\n"

        # Add current session conversation
        for message in conversation_history[-6:]:
            history_text += (
                f"{message['role']}: {message['text']}\n"
            )

        prompt = f"""
You are ATLAS, a friendly personal AI desktop assistant.

Personality:
- Friendly
- Helpful
- Natural
- Polite
- Keep responses reasonably short for voice output.

Recent conversation:
{history_text}

User's latest message:
{question}

Answer naturally using the conversation context when relevant.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        answer = response.text.strip()

        # Update current session history
        conversation_history.append({
            "role": "user",
            "text": question
        })
        conversation_history.append({
            "role": "ATLAS",
            "text": answer
        })

        return answer

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I am having trouble connecting to Gemini."

#Generate email
def generate_email(request):
    prompt = f"""
You are Atlas, a helpful AI assistant.

Create a professional and polite email based on the user's request.

User request:
{request}

Return only the email draft.
Include:
- Subject
- Greeting
- Email body
- Closing

Keep it concise and suitable for a college student.
"""

    try:
        if client is None:
            return "Gemini AI is not connected."

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:
        print("Email Generation Error:", e)
        return "Sorry, I could not generate the email."
#AI Chart geneator
def create_chart(chart_data):
    try:
        import matplotlib.pyplot as plt
        import re

        # Find category + number pairs from voice input
        pattern = r'([A-Za-z]+)\s+(\d+(?:\.\d+)?)'
        matches = re.findall(pattern, chart_data)

        if len(matches) < 2:
            return "I could not understand the chart data."

        labels = []
        values = []

        for label, value in matches:
            labels.append(label)
            values.append(float(value))

        plt.figure(figsize=(8, 5))

        plt.bar(labels, values)

        plt.title("Atlas Generated Chart")
        plt.xlabel("Category")
        plt.ylabel("Valueweather")

        plt.tight_layout()

        plt.savefig("Atlas_Chart.png")
        plt.show()

        return "The chart has been created successfully."

    except Exception as e:
        print("Chart Error:", e)
        return "Sorry, I could not create the chart."
#Speaker
speaker=win32com.client.Dispatch("SAPI.SpVoice")

#Function to speak
def say(text):
    if text:
        speaker.Speak(text)

#Speech Recognition
def take_command():
    r=sr.Recognizer()
    r.pause_threshold=1.5
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio=r.listen(source)
            print("Recognizing...")
            query=r.recognize_google(audio,language="en-in")
            print(f"User said:{query}")
            return query.lower().strip()
    except sr.UnknownValueError:
            return ""
    except sr.RequestError as e:
            print("Speech recognition error:", e)
            return ""
    except Exception as e:
            return ""

#Lock computer
def lock_computer():
    say("Locking Computer")
    ctypes.windll.user32.LockWorkStation()

#Screenshot
def take_screenshot():
    screenshot=pyautogui.screenshot()
    screenshot.save("Screenshot.png")
    say("Sceenshot taken and saved.")
    print("Screenshot saved as screenshot.png")

#play music 
def play_music(song):
    try:
        say("Playing " + song)
        pywhatkit.playonyt(song)
    except Exception as e:
            print("Music error:", e)
            say("I could not play that song.")

#Battery status
def battery_status():
    battery = psutil.sensors_battery()
    if battery is not None:
        percent = battery.percent
        if battery.power_plugged:
            say(f"Your battery is {percent} percent and charging.")
        else:
            say(f"Your battery is {percent} percent.")
        print(f"Battery: {percent}%")

#Tell time
def tell_time():
    time=datetime.datetime.now().strftime("%H:%M:%S")
    say("The time is" + time)

#Tell date
def tell_date():
    date=datetime.datetime.now().strftime("%d %B %Y")
    say("Today's date is" + date)

#Open Camera
def open_camera():
    say("Opening camera")
    subprocess.run("start microsoft.windows.camera:", shell=True)

#Google Search
def google_search(query):
    search_query = query.replace("search", "", 1).strip()

    if search_query:
        say("Searching Google for " + search_query)
        webbrowser.open(
            "https://www.google.com/search?q=" +
            search_query.replace(" ", "+")
        )
    else:
        say("Please tell me what you want to search.")

#Open Whatsapp
def open_whatsapp():
    say("Opening WhatsApp")
    webbrowser.open("https://web.whatsapp.com")

#Open Applications
def open_application(app):
    say("Opening " + app)

    if app == "notepad":
        os.startfile("notepad.exe")
    elif app == "calculator":
        os.startfile("calc.exe")
    elif app == "paint":
         os.startfile("mspaint.exe")

#Flip Clock
def open_flipclock():
    say("Opening Flip Clock")
    webbrowser.open("https://www.flipclock.net/")

# ======================================================
# GUI COMMAND EXECUTOR
# ======================================================

paused = False
Atlas_running = True

def run_Atlas():
    global paused, Atlas_running
    while True:
        if not Atlas_running:
            break
        if paused:
            time.sleep(0.1)
            continue
        query=take_command()
        if query == "":
         continue

        # EXIT
        if query in ["exit","quit","stop","Atlas exit"]:
            say("Goodbye!")
            print("Atlas stopped.")
            break

        # PAUSE
        if query in ["pause","Atlas pause"]:
            paused = True
            say("Okay, I am paused. Say back when you want me to continue.")
            print("Atlas paused.")
            continue

        # RESUME WHILE PAUSED
        if paused:
            if query in ["back","resume","Atlas back","Atlas resume"]:
                paused = False
                say("Welcome back. I am ready.")
                print("Atlas resumed.")
            continue
         
        #Websites
        sites = [["youtube", "https://www.youtube.com"], ["wikipedia", "https://www.wikipedia.com"], ["google", "https://www.google.com"],]
        site_opened = False
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                say("Opening site")
                webbrowser.open(site[1])
                site_opened = True
                break
            if site_opened:
                continue
        #Time
        if "time" in query:
            tell_time()
            continue
        #Date
        if "date" in query:
            tell_date()
            continue

        #Battery Status
        if "battery" in query:
            battery_status()
            continue

        #Screenshot
        if "screenshot" in query:
            take_screenshot()
            continue

        # Google Search
        if query.lower().startswith("search"):
            google_search(query)
            continue

        #Camera
        if "open camera" in query:
            open_camera()
            continue

        #Flip Clock
        if "open flip clock" in query:
            open_flipclock()
            continue

        #WhatsApp
        if "open whatsapp" in query:
            open_whatsapp()
            continue

        #Lock Computer
        if "lock computer" in query or "lock my computer" in query: 
            lock_computer()
            continue
        
        # Open Applications

        if "open notepad" in query:
            open_application("notepad")
            continue

        if "open calculator" in query:
            open_application("calculator")
            continue

        if "open paint" in query:
            open_application("paint")
            continue

        #Play music
        if query.lower().startswith("play"):
            song = query.lower().replace("play", "", 1).strip()

            if song:
                play_music(song)
            else:
                say("Please tell me the song name.")
                continue

        # AI EMAIL GENERATOR
        if "write an email" in query or "generate an email" in query:
            email_request = query

            email = generate_email(email_request)

            print("\nAtlas EMAIL:")
            print(email)

            say("I have generated the email for you.")
            continue
        # AI CHART GENERATOR
        if "create a chart" in query or "make a chart" in query or "generate a chart" in query:
            print("Atlas: Please provide the chart data.")

            say("Please provide the chart data.")

            chart_data = take_command()

            if chart_data:
                result = create_chart(chart_data)

                print("Atlas:", result)
                say(result)

            continue
        
        answer = ask_gemini(query)
        print("Atlas:", answer)

        save_chat(query, answer)

        say(answer)
        continue

            

# ======================================================
# START Atlas: GUI on main thread, voice assistant in background
# MAIN PROGRAM
# ======================================================
if __name__ == "__main__":
    create_database()
    print("Hello I am Atlas")
    say("Hello I am Atlas")

    def set_pause():
        global paused
        paused = True

    def set_resume():
        global paused
        paused = False

    def stop_Atlas():
        global Atlas_running
        Atlas_running = False

    frontend.pause_callback = set_pause
    frontend.resume_callback = set_resume
    frontend.exit_callback = stop_Atlas

    threading.Thread(target=run_Atlas, daemon=True).start()
    frontend.start_frontend()
