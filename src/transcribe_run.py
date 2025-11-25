# src/transcribe_run.py
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.stt import transcribe_file

audio_path = str(PROJECT_ROOT / "src" / "tmp_audio" / "57380b4c71514393b03fc0cc184c3f15.wav")
print("[RUN] Will transcribe with SpeechRecognition:", audio_path)
text = transcribe_file(audio_path)
print("[RUN] Final transcription:")
print(text)
