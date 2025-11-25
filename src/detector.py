# src/detector.py
from preprocess import normalize_text
import re

# lightweight rule patterns
RULE_PATTERNS = {
    'otp_request': ['otp', 'one time password', 'one-time password', 'share the code', 'send the code', 'provide the code'],
    'urgency': ['act now', 'immediately', 'urgent', 'asap', 'within 24 hours', 'right now', 'do it now'],
    'reward': ['congratulations', 'you won', 'prize', 'claim your reward', 'lottery', 'you have won', 'jackpot'],
    'threat': ['arrest', 'legal action', 'penalty', 'fine', 'sued', 'police'],
    'money_request': ['send money', 'transfer', 'upi', 'account number', 'bank account', 'pay now', 'pay immediately']
}

# verbs/phrases that indicate the caller is *asking the user to disclose* the OTP or a code
OTP_EXPLICIT_VERBS = ['share', 'send', 'give', 'tell', 'read', 'enter', 'provide', 'type', 'paste']

def rule_checks(text: str):
    """
    Return dict of pattern -> bool, after normalizing text.
    Also returns a helper flag 'otp_explicit_request' = True if text contains both otp token and an explicit verb.
    """
    norm = normalize_text(text)
    flags = {}
    for key, phrases in RULE_PATTERNS.items():
        flags[key] = any(p in norm for p in phrases)
    # detect numeric tokens like <NUM>
    flags['has_large_num'] = bool(re.search(r'<NUM>', norm)) or bool(re.search(r'\d{6,}', text))

    # OTP explicit request detection: otp mention AND any explicit verb nearby
    flags['otp_explicit_request'] = False
    if 'otp' in norm:
        # simple proximity check: does any explicit verb appear in the sentence?
        for v in OTP_EXPLICIT_VERBS:
            if v in norm:
                flags['otp_explicit_request'] = True
                break
        # also check verb patterns like "please share the otp" or "enter the otp"
        if not flags['otp_explicit_request']:
            # regex for verb + optional words + otp
            if re.search(r'(' + '|'.join(OTP_EXPLICIT_VERBS) + r')\s+\w{0,6}\s*otp', norm):
                flags['otp_explicit_request'] = True

    return flags

def summarize_flags(flags: dict) -> str:
    """
    Create a short human-readable summary of flags set.
    """
    trues = [k for k, v in flags.items() if v and k != 'otp_explicit_request']
    extra = []
    if flags.get('otp_explicit_request'):
        extra.append('otp_explicit_request')
    if not trues and not extra:
        return "No rule-based flags detected."
    combined = ", ".join(trues + extra)
    return "Flags detected: " + combined
