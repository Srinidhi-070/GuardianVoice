# src/run_analysis.py
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.stt import transcribe_file
from src.detector import rule_checks, summarize_flags
from src.scorer import load_model_bundle, get_ml_prob, combine_scores
from src.tts_warn import speak_simple

AUDIO_FILE = PROJECT_ROOT / "src" / "tmp_audio" / "57380b4c71514393b03fc0cc184c3f15.wav"

ALERT_THRESHOLD = 0.6
ESCALATE_THRESHOLD = 0.85

def run_once(audio_path):
    print("[RUN] Audio:", audio_path)
    text = transcribe_file(str(audio_path))
    print("[RUN] Transcript:", repr(text))

    flags = rule_checks(text)
    print("[RUN] Rule flags:", flags)
    print("[RUN]", summarize_flags(flags))

    bundle = load_model_bundle()
    ml_prob = get_ml_prob(text, bundle)
    print(f"[RUN] ML prob(scam): {ml_prob}")

    # pass the original text into combine_scores (needed for whitelist logic)
    risk = combine_scores(flags, ml_prob, text)
    print(f"[RUN] Combined risk score: {risk:.3f}")

    if risk >= ESCALATE_THRESHOLD:
        speak_simple("This call looks dangerous. Do not share any codes or bank details. Please hang up and call a trusted person.", severity=3)
    elif risk >= ALERT_THRESHOLD:
        speak_simple("This call seems suspicious. Do not share any personal or banking details. Please hang up.", severity=2)
    else:
        print("[RUN] Low risk — no spoken warning.")

if __name__ == "__main__":
    run_once(AUDIO_FILE)
