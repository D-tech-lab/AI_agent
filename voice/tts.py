# E:\agentic_ai_lab\voice\tts.py
import pyttsx3
from config import TTS_RATE, TTS_VOLUME, TTS_MAX_CHARS

def speak(text: str) -> None:
    if not text:
        return
    spoken = text if len(text) <= TTS_MAX_CHARS else text[:TTS_MAX_CHARS] + "..."
    engine = pyttsx3.init()
    engine.setProperty("rate", TTS_RATE)
    engine.setProperty("volume", TTS_VOLUME)
    engine.say(spoken)
    engine.runAndWait()
    engine.stop()