# src/analyze_test.py
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

# we will use the transcription result we already saw
from src.stt import transcribe_file
from src.detector import rule_checks, summarize_flags
from src.preprocess import normalize_text

audio_file = str(PROJECT_ROOT / "src" / "tmp_audio" / "57380b4c71514393b03fc0cc184c3f15.wav")
print("[TEST] Audio file:", audio_file)

# transcribe again (optional) or set a manual text
text = transcribe_file(audio_file)
print("[TEST] Raw transcription:", repr(text))

normalized = normalize_text(text)
print("[TEST] Normalized text:", repr(normalized))

flags = rule_checks(text)
print("[TEST] Rule flags:", flags)
print("[TEST]", summarize_flags(flags))
