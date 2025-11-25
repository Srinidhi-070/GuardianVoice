# src/stt.py
import sys
from pathlib import Path
import speech_recognition as sr

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def transcribe_file(filepath):
    """
    Simple STT using SpeechRecognition + Google Web Speech API.
    Requires internet. Good for prototype/demo.
    """
    recognizer = sr.Recognizer()
    wav_path = str(filepath)
    print("[STT-SR] Transcribing (Google API) file:", wav_path)
    try:
        with sr.AudioFile(wav_path) as source:
            audio = recognizer.record(source)
        # use Google's free API (no key) — has usage limits but fine for demo
        text = recognizer.recognize_google(audio)
        print("[STT-SR] Transcription success (preview):", text[:200])
        return text
    except sr.UnknownValueError:
        print("[STT-SR] Google Speech Recognition could not understand audio")
        return ""
    except sr.RequestError as e:
        print(f"[STT-SR] Could not request results from Google Speech Recognition service; {e}")
        return ""
    except Exception as e:
        print("[STT-SR] Unexpected STT error:", e)
        return ""
