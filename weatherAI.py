
import pyttsx3
import time
import requests
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

city = input("What city do you live in?   ")
webpage = requests.get(f'https://wttr.in/{city}')
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash-lite")
speech_engine = pyttsx3.init()


if webpage.status_code == 200:
    print(webpage.text)
    response = model.generate_content(f"based on {webpage.text}, tell me what the weather is like and what i should be wearing in two sentences. With a format similar to: 'In {city} you should be wearing...'. Make sure all the units are said in words")
    to_read = str(response.text)


elif webpage.status_code == 500:
    print("ERROR: location cannot be found")
    speech_engine.say("Location could not be found")
    to_read = "ERROR: Cannot find location"
print(to_read)
time.sleep(0.5)
speech_engine.say(to_read)
speech_engine.runAndWait()
time.sleep(0.5)
print("done")


