# src/scorer.py
import os
from pathlib import Path
import joblib
import numpy as np
from scipy.sparse import hstack, csr_matrix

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
    # text features (TF-IDF)
    X_text = vect.transform([text])

    # numeric features should match what training used: digit_ratio, otp_count, len_chars
    def digit_ratio(t):
        if not t:
            return 0.0
        digits = sum(c.isdigit() for c in t)
        return digits / max(1, len(t))

    def otp_count(t):
        if not t:
            return 0
        tt = t.lower()
        return tt.count('otp') + tt.count('one time password') + tt.count('one-time password')

    num_feats = np.array([[digit_ratio(text), otp_count(text), len(text)]], dtype=float)
    # decide whether to append numeric features based on classifier's expected feature count
    try:
        n_expected = clf.coef_.shape[1]
    except Exception:
        n_expected = getattr(clf, 'n_features_in_', None)

    # If classifier expects extra numeric features (text_features + 3), append them.
    try:
        if n_expected is None:
            # unknown expected size — attempt to append numeric features
            X_full = hstack([X_text, csr_matrix(num_feats)])
        else:
            n_text = X_text.shape[1]
            if n_expected == n_text:
                # model trained on TF-IDF only
                X_full = X_text
            elif n_expected == n_text + num_feats.shape[1]:
                X_full = hstack([X_text, csr_matrix(num_feats)])
            elif n_expected > n_text:
                # attempt to pad numeric features with zeros to match expected
                pad = np.zeros((1, n_expected - n_text))
                X_full = hstack([X_text, csr_matrix(pad)])
            else:
                # classifier expects fewer features than TF-IDF provides — fall back to TF-IDF only
                X_full = X_text

        prob = float(clf.predict_proba(X_full)[0][1])
        return prob
    except ValueError as e:
        # feature mismatch — try fallback to TF-IDF only
        try:
            prob = float(clf.predict_proba(X_text)[0][1])
            return prob
        except Exception:
            raise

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
