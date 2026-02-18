import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.say(text)
    engine.runAndWait()

def listen_offline():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Calibrating ambient noise, please wait...")
        r.adjust_for_ambient_noise(source, duration=1.5)
        print("Listening...")
        audio = r.listen(source)
    try:
        text = r.recognize_sphinx(audio)
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Sorry, could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"Sphinx error; {e}")
        return None

if __name__ == "__main__":
    spoken_text = listen_offline()
    if spoken_text:
        speak(f"You said: {spoken_text}")
    else:
        speak("Sorry, I did not catch that.")
