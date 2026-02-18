import subprocess
import threading
import pyttsx3
import whisper as whisper
import sounddevice as sd
import numpy as np
import tempfile
import ollama

# Initialize TTS engine
engine = pyttsx3.init()

# Load Whisper modelimport torch
import whisper

model_path = r"D:\Mini Project\AI_Personal_Assistant\models\whisper-base\pytorch_model.bin"
model = whisper.load_model("base")  # base architecture
state_dict = torch.load(model_path, map_location=torch.device("cpu"))
model.load_state_dict(state_dict)


def record_audio(duration=5, samplerate=16000):
    print("🎙️ Listening...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='float32')
    sd.wait()
    return np.squeeze(audio)

def transcribe_audio(audio):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as f:
        whisper.audio.write_audio(f.name, audio, 16000)
        result = model.transcribe(f.name)
    return result["text"]

def speak(text):
    def _speak():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_speak).start()

def generate_reply(prompt):
    try:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']
    except Exception as e:
        return f"Error while contacting Ollama: {e}"

print("Assistant: Assistant is online. How may I help you?")
while True:
    audio = record_audio()
    print("🧠 Transcribing...")
    text = transcribe_audio(audio).strip()
    if not text:
        continue
    print(f"🗣️ You said: {text}")
    
    if text.lower() in ["exit", "quit", "stop listening"]:
        speak("Goodbye!")
        break

    reply = generate_reply(text)
    print(f"Assistant: {reply}")
    speak(reply)
