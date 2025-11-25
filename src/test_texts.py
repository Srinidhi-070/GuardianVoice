# src/test_texts.py
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.detector import rule_checks, summarize_flags
from src.scorer import load_model_bundle, get_ml_prob, combine_scores

bundle = load_model_bundle()

TEST_SENTENCES = [
    # scam-like
    "Congratulations! You have won a prize. To claim, provide your bank account details now.",
    "This is the bank. Your account is blocked. Please share the OTP sent to your number.",
    "Act now or your electricity will be cut off. Pay immediately via UPI.",
    "You are the lucky winner of lottery. Call and share account number to receive money.",
    "This is police. Pay a fine immediately or we will arrest you. Transfer money now.",
    "Please send the OTP to confirm your identity.",
    # edge / ambiguous
    "Your electricity bill is due next week. Please check your account online.",
    "Reminder: meeting rescheduled to 3 PM tomorrow.",
    "Hi, can you confirm your bank account for refund? (legit)",
    "We need to verify your OTP for security reasons.",
    "Package delivery scheduled today between 2 and 4 pm. Keep your phone ready.",
    # small variations
    "You've won! Call us to claim your jackpot prize now.",
    "Please transfer 20000 to this account to avoid penalty."
]

def analyze_text(text):
    flags = rule_checks(text)
    ml = get_ml_prob(text, bundle)
    risk = combine_scores(flags, ml, text)
    return flags, ml, risk

if __name__ == "__main__":
    for i, s in enumerate(TEST_SENTENCES, 1):
        flags, ml, risk = analyze_text(s)
        print(f"\n[{i}] TEXT: {s}")
        print("   flags:", flags)
        print(f"   ml_prob: {ml}")
        print(f"   combined_risk: {risk:.3f}")
        if risk >= 0.85:
            print("   ACTION: ESCALATE (danger)")
        elif risk >= 0.6:
            print("   ACTION: ALERT (suspicious)")
        else:
            print("   ACTION: NO WARNING (low risk)")
