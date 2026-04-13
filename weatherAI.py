
import pyttsx3
import time
import requests
import google.generativeai as genai
city = input("What city do you live in?   ")
webpage = requests.get(f'https://wttr.in/{city}')
genai.configure(api_key="Your Google API key")
model = genai.GenerativeModel("gemini model")
speech_engine = pyttsx3.init()


response = model.generate_content(f"based on {webpage.text}, tell me what the weather is like and what i should be wearing in two sentences. With a format similar to: 'In {city} you should be wearing...'. Make sure all the units are said in words")
to_read = str(response.text)

if webpage.status_code == 200:
    print(webpage.text)
print(to_read)
time.sleep(0.5)
speech_engine.say(response.text)
speech_engine.runAndWait()
time.sleep(0.5)
print("done")


