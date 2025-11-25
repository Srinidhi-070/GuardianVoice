# src/scorer.py
import os
from pathlib import Path
import joblib

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "classifier" / "tfidf_logreg.joblib"

# context whitelist phrases that often indicate legitimate admin/refund messages
WHITELIST_PHRASES = [
    "refund", "for refund", "customer service", "order", "tracking id", "tracking number",
    "confirmation", "confirm your order", "confirm your appointment", "delivery", "invoice",
    "official", "support", "support team", "order id", "transaction id"
]

def load_model_bundle():
    if MODEL_PATH.exists():
        bundle = joblib.load(MODEL_PATH)
        return bundle
    else:
        return None

def get_ml_prob(text, bundle):
    """
    Return probability that `text` is scam (0..1), or None if no model.
    """
    if bundle is None:
        return None
    vect, clf = bundle['vectorizer'], bundle['clf']
    X = vect.transform([text])
    prob = float(clf.predict_proba(X)[0][1])
    return prob

def text_is_whitelisted(text: str):
    if not text:
        return False
    t = text.lower()
    return any(p in t for p in WHITELIST_PHRASES)

def combine_scores(rule_flags: dict, ml_prob: float, text: str = ""):
    """
    Combine rule flags and ml_prob into a single risk score [0,1].
    Heavier weight on rules (conservative for elders).
    This version uses lightweight whitelist logic and explicit-otp detection to reduce false alarms.
    """
    # default rule_score
    rule_score = 0.0

    # MONEY REQUEST handling
    if rule_flags.get('money_request'):
        if text_is_whitelisted(text) and (ml_prob is None or ml_prob < 0.60):
            rule_score = 0.2
        else:
            rule_score = 1.0

    # OTP handling: escalate only if explicit request to share OTP present
    elif rule_flags.get('otp_request'):
        if rule_flags.get('otp_explicit_request'):
            # explicit ask to share OTP -> high risk
            rule_score = 1.0
        else:
            # only a mention of OTP (e.g., "we need to verify your OTP") -> soften
            if text_is_whitelisted(text) and (ml_prob is None or ml_prob < 0.55):
                rule_score = 0.4
            else:
                # moderate suspicion if ML is moderately high
                rule_score = 0.6 if (ml_prob is not None and ml_prob >= 0.6) else 0.4

    else:
        # any other rule true (reward, threat, urgency) gives medium score
        rule_score = 0.6 if any(rule_flags.values()) else 0.0

    ml_score = float(ml_prob) if ml_prob is not None else 0.0
    heur = 0.3 if rule_flags.get('has_large_num') else 0.0

    w_rule, w_ml, w_heur = 0.55, 0.35, 0.10
    risk = w_rule * rule_score + w_ml * ml_score + w_heur * heur
    risk = max(0.0, min(1.0, risk))
    return risk
