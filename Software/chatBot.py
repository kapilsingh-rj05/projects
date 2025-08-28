import speech_recognition as sr
import pygame

# Initialize the mixer
pygame.mixer.init()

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

# Call the function
speechToText()