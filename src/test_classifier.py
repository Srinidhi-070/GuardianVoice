# src/test_classifier.py
import os, sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.stt import transcribe_file
from src.detector import rule_checks
import joblib

MODEL_PATH = PROJECT_ROOT / "models" / "classifier" / "tfidf_logreg.joblib"
AUDIO_FILE = PROJECT_ROOT / "src" / "tmp_audio" / "57380b4c71514393b03fc0cc184c3f15.wav"

def load_model(path):
    if not path.exists():
        print("[TEST] Model not found at", path)
        return None
    bundle = joblib.load(path)
    print("[TEST] Loaded model from", path)
    return bundle

def run_test():
    print("[TEST] Transcribing audio file:", AUDIO_FILE)
    text = transcribe_file(str(AUDIO_FILE))
    print("[TEST] Transcription:", repr(text))

    print("\n[TEST] Rule-based flags:")
    flags = rule_checks(text)
    print(flags)

    print("\n[TEST] ML classifier:")
    bundle = load_model(MODEL_PATH)
    if bundle:
        vect, clf = bundle['vectorizer'], bundle['clf']
        X = vect.transform([text])
        prob = clf.predict_proba(X)[0][1]
        pred = clf.predict(X)[0]
        print(f"[TEST] ML prob(scam) = {prob:.3f}, prediction = {pred}")
    else:
        print("[TEST] No ML model loaded. Run trainer.py first.")

if __name__ == "__main__":
    run_test()
