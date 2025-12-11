"""
src/data_prep.py

Builds a seeded dataset with light, dependency-free augmentations
and writes `data/scam_dataset.csv` ready for training.

Usage:
    python src/data_prep.py

Produces: data/scam_dataset.csv
"""
from pathlib import Path
import random
import csv
import re

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)
OUT_CSV = DATA_DIR / "scam_dataset.csv"

# Seed templates (extend these as needed)
SCAM_TEMPLATES = [
    "Congratulations, you have won a prize. To claim, provide your bank account details now.",
    "This is the bank. Your account is blocked. Please share the OTP sent to your number.",
    "Act now or your electricity will be cut off. Pay immediately via UPI.",
    "You are the lucky winner of a lottery. Call and share your account number to receive money.",
    "This is the police — pay a fine immediately or we will arrest you. Transfer money now.",
    "Please send the OTP to confirm your identity.",
    "Transfer money now to avoid penalties.",
    "Claim your reward by providing account details.",
    "We processed a refund, please send it back immediately to this account.",
    "Give me your card number and expiry — we need to verify your account now."
]

SAFE_TEMPLATES = [
    "Hello, this is a reminder for your appointment tomorrow at 10 AM.",
    "Your electricity bill is due next week. Please check your account online.",
    "Hi, I will visit you on Sunday. Call me if you need anything.",
    "Package delivery scheduled today between 2 and 4 pm. Keep your phone ready.",
    "This is customer service confirming your recent order, tracking ID 12345.",
    "Could you please confirm your address for delivery?",
    "Reminder: meeting rescheduled to 3 PM tomorrow.",
    "Your table reservation is confirmed for tonight.",
    "We issued a refund, you will receive it within 3-5 business days.",
    "Hey, did you pick up the groceries?"
]

# small helper augmentations that don't require external libraries
def mask_digits(text):
    # replace sequences of digits with <NUM>
    return re.sub(r"\d+", "<NUM>", text)

def inject_filler(text, p=0.15):
    fillers = ["please", "quickly", "right away", "now"]
    words = text.split()
    if random.random() < p and len(words) > 3:
        i = random.randint(1, len(words)-2)
        words.insert(i, random.choice(fillers))
    return " ".join(words)

def swap_two_words(text, p=0.1):
    words = text.split()
    if len(words) > 3 and random.random() < p:
        i = random.randint(0, len(words)-2)
        words[i], words[i+1] = words[i+1], words[i]
    return " ".join(words)

def simple_paraphrase(text):
    # a few deterministic lightweight paraphrases
    t = text
    t = t.replace("provide your bank account details", "share your bank details")
    t = t.replace("share the OTP", "send the code")
    t = t.replace("Transfer money now", "Send the money now")
    t = t.replace("claim your reward", "collect your reward")
    return t

def augment_text(text, num_aug=4):
    out = [text]
    for i in range(num_aug):
        t = text
        # apply a sequence of small transforms
        if random.random() < 0.6:
            t = mask_digits(t)
        if random.random() < 0.5:
            t = inject_filler(t)
        if random.random() < 0.3:
            t = swap_two_words(t)
        if random.random() < 0.5:
            t = simple_paraphrase(t)
        # small punctuation variation
        if random.random() < 0.2:
            t = t.rstrip('.') + '...'
        out.append(t)
    # unique
    uniq = []
    for s in out:
        if s not in uniq:
            uniq.append(s)
    return uniq


def build_dataset(positive_templates=SCAM_TEMPLATES, negative_templates=SAFE_TEMPLATES, scale=20, seed=42):
    random.seed(seed)
    rows = []
    # For each template, produce augmentations
    for t in positive_templates:
        aug = augment_text(t, num_aug=6)
        # each template contributes `scale` * len(aug) positive examples by slight sampling
        for _ in range(scale):
            for a in aug:
                rows.append((a, 1))
    for t in negative_templates:
        aug = augment_text(t, num_aug=6)
        for _ in range(scale):
            for a in aug:
                rows.append((a, 0))
    random.shuffle(rows)
    # limit to a reasonable size if too big
    MAX_ROWS = 20000
    if len(rows) > MAX_ROWS:
        rows = rows[:MAX_ROWS]
    # write CSV
    with OUT_CSV.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['text','label'])
        for t, l in rows:
            writer.writerow([t, l])
    print(f"Wrote dataset to {OUT_CSV} ({len(rows)} rows)")
    return OUT_CSV

if __name__ == '__main__':
    # default: build a midsize dataset
    build_dataset(scale=30)
