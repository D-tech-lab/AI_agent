# io/stt.py
import speech_recognition as sr

_recognizer = sr.Recognizer()

def listen(timeout: float = 5.0) -> str | None:
    """Capture mic input and return text. Returns None on failure."""
    try:
        with sr.Microphone() as source:
            _recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = _recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
        return _recognizer.recognize_google(audio)
    except (sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError):
        return None