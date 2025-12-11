# src/run_guardian.py
import sys
from pathlib import Path

# force project root into path so "src" can be imported
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import os
import time
import json
from datetime import datetime

from src.audio_listener import record_chunk
from src.stt import transcribe_file
from src.detector import rule_checks, summarize_flags
from src.scorer import load_model_bundle, get_ml_prob, combine_scores
from src.tts_warn import speak_simple

# config (tune these defaults)
CHUNK_DURATION = 15          # seconds recorded per chunk
ALERT_THRESHOLD = 0.6        # speak a warning
ESCALATE_THRESHOLD = 0.85    # stronger action (log + escalate)
PAUSE_BETWEEN_CHUNKS = 0.4   # seconds

# places for logs and optional escalation
LOG_DIR = PROJECT_ROOT / "logs"
ALERT_DIR = PROJECT_ROOT / "alerts"
LOG_DIR.mkdir(exist_ok=True)
ALERT_DIR.mkdir(exist_ok=True)

# load classifier once
MODEL_BUNDLE = load_model_bundle()

def save_log(entry: dict):
    ts = int(time.time())
    fname = LOG_DIR / f"incident_{ts}.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(entry, f, ensure_ascii=False, indent=2)
    print("[LOG] saved:", fname)

def write_alert_stub(entry: dict):
    """
    Simulate escalation: write an alert file the guardian can read.
    (In real system you'd send SMS / push / email via secure API.)
    """
    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    fname = ALERT_DIR / f"alert_{ts}.txt"
    with open(fname, "w", encoding="utf-8") as f:
        f.write("ALERT GENERATED\n\n")
        f.write(json.dumps(entry, ensure_ascii=False, indent=2))
    print("[ALERT] written:", fname)

def analyze_and_act(audio_path: str):
    # 1) STT
    text = transcribe_file(audio_path)
    if not text or text.strip() == "":
        print("[RUN] Empty transcription — ignoring.")
        return

    # 2) Rule checks & ML
    flags = rule_checks(text)
    try:
        ml_prob = get_ml_prob(text, MODEL_BUNDLE)
    except ValueError as e:
        # Clear diagnostic when feature-size mismatch or similar occurs
        print("[ERROR] ML model prediction failed:", str(e))
        print("[ERROR] This often happens when the loaded classifier expects a different number of input features (e.g. TF-IDF + numeric features).")
        print("[ERROR] Consider retraining the TF-IDF model in this environment or ensure the scorer appends numeric features used during training.")
        # fallback: set ml_prob to None so rules still operate
        ml_prob = None

    # --- load thresholds from config if present (optional live tuning) ---
    alert_th = ALERT_THRESHOLD
    escalate_th = ESCALATE_THRESHOLD
    cfg_path = PROJECT_ROOT / "config.json"
    if cfg_path.exists():
        try:
            _cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            alert_th = float(_cfg.get("ALERT_THRESHOLD", alert_th))
            escalate_th = float(_cfg.get("ESCALATE_THRESHOLD", escalate_th))
        except Exception:
            pass

    # compute risk using the scorer
    risk = combine_scores(flags, ml_prob, text)

    # 3) Decide and act
    entry = {
        "ts": time.time(),
        "audio_file": str(audio_path),
        "transcript": text,
        "normalized": None,
        "flags": flags,
        "ml_prob": ml_prob,
        "risk": risk
    }

    # human-readable summary
    print("---- ANALYSIS ----")
    print("transcript:", text)
    print("flags:", flags)
    print("ml_prob:", ml_prob)
    print(f"risk: {risk:.3f}")

    # speak or escalate using local thresholds (alert_th, escalate_th)
    if risk >= escalate_th:
        # high urgency: speak and create alert
        speak_simple("This call looks dangerous. Do not share any codes or bank details. Please hang up and call a trusted person.", severity=3)
        entry["action"] = "escalate"
        save_log(entry)
        write_alert_stub(entry)
    elif risk >= alert_th:
        # warn but no automatic escalation
        # craft contextual message if OTP or money_request
        if flags.get("otp_explicit_request") or flags.get("money_request"):
            speak_simple("This call requests codes or money. Do not share OTPs or your bank details. Hang up and verify with your bank.", severity=2)
        else:
            speak_simple("This call seems suspicious. Do not share personal or banking details. Please hang up.", severity=2)
        entry["action"] = "warn"
        save_log(entry)
    else:
        entry["action"] = "no_action"
        print("[RUN] Low risk — no spoken warning.")
        # optionally still log low-risk transcripts for analysis (disabled by default)
        # save_log(entry)

def run_forever():
    print("=== GuardianVoice running (Ctrl+C to stop) ===")
    try:
        while True:
            # 1. record chunk
            audio_file = record_chunk(duration=CHUNK_DURATION)
            # 2. analyze + act
            analyze_and_act(audio_file)
            # small pause
            time.sleep(PAUSE_BETWEEN_CHUNKS)
    except KeyboardInterrupt:
        print("\n[STOP] GuardianVoice stopped by user.")

if __name__ == "__main__":
    run_forever()
