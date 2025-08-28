import pyttsx3

def text_to_speech(text, voice_index=0, rate=180, volume=1.0):
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")

    engine.setProperty('voice', voices[voice_index].id)
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

    engine.say(text)
    engine.runAndWait()

text = "Hello, I am Jarvis. How can I help you sir??"

text_to_speech(text)