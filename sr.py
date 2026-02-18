import speech_recognition as sr

print("Testing microphone...")
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Mic ready. Speak now.")
    audio = r.listen(source)
    print("Captured something!")
