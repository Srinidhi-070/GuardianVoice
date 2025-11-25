# src/tts_warn.py
import pyttsx3
import time

_engine = None

def _init_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty('rate', 140)
        _engine.setProperty('volume', 1.0)
    return _engine

def speak_simple(msg: str, severity:int=2):
    """
    severity: 1=notice, 2=warning, 3=danger (controls prefix)
    """
    engine = _init_engine()
    prefix = {1: "Notice. ", 2: "Warning. ", 3: "Attention. "}.get(severity, "Warning. ")
    full = prefix + msg
    print("[TTS] Speaking:", full)
    engine.say(full)
    engine.runAndWait()
    time.sleep(0.2)
