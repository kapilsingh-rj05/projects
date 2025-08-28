import speech_recognition as sr
import pygame
import pyttsx3
import google.generativeai as genai

# Initialize the mixer
pygame.mixer.init()

genai.configure(api_key = "AIzaSyDiVsFSgM-BMRfSW_96mm3_i48OwETyGSI")

def play_sound(file_path):
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(5)

def speechToText():
    recognizer = sr.Recognizer()  # Corrected from sr.recognize()

    with sr.Microphone() as source:
        print("Listening...")
        play_sound("../Resources/listen.mp3")
        audio = recognizer.listen(source)

        play_sound("../Resources/convert.mp3")
        text = recognizer.recognize_google(audio)
        print("You said: " + text)
        return text

def gemini_api(text):
    model = genai.GenerativeModel(model_name="gemini-2.0-flash")
    response = model.generate_content(text)
    print(response.text)
    return response.text


def text_to_speech(text, voice_index=0, rate=180, volume=1.0):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")

    engine.setProperty('voice', voices[voice_index].id)
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

    engine.say(text)
    engine.runAndWait()

while True:
    text1 = speechToText()
    text2 = gemini_api(text1)
    text_to_speech(text2)