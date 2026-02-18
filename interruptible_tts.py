import pyttsx3
import threading

_engine = pyttsx3.init()
_engine.setProperty('rate', 175)
_speaking_thread = None
_interrupt_flag = threading.Event()
_lock = threading.Lock()

def _speak_worker(text):
    _interrupt_flag.clear()
    for sentence in text.split('. '):
        if _interrupt_flag.is_set():
            with _lock:
                _engine.stop()
            break
        with _lock:
            _engine.say(sentence)
            _engine.runAndWait()
    _interrupt_flag.clear()

def speak(text, interruptible=True):
    global _speaking_thread
    stop_speech()   # Stop any previous speech

    if not text:
        return
    _speaking_thread = threading.Thread(target=_speak_worker, args=(text,))
    _speaking_thread.daemon = True
    _speaking_thread.start()

def stop_speech():
    _interrupt_flag.set()
    with _lock:
        _engine.stop()
    global _speaking_thread
    if _speaking_thread and _speaking_thread.is_alive():
        _speaking_thread.join(timeout=0.1)

def is_speaking():
    return _speaking_thread
