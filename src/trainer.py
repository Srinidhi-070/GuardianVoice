# src/trainer.py
import os
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models" / "classifier"
DATA_CSV = DATA_DIR / "scam_examples.csv"
MODELS_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

def generate_synthetic_dataset():
    scam_texts = [
        "Congratulations, you have won a prize. To claim, provide your bank account details now.",
        "This is the bank. Your account is blocked. Please share the OTP sent to your number.",
        "Act now or your electricity will be cut off. Pay immediately via UPI.",
        "You are the lucky winner of lottery. Call and share account number to receive money.",
        "This is police. Pay a fine immediately or we will arrest you. Transfer money now.",
        "Please send the OTP to confirm your identity.",
        "Transfer money now to avoid penalties.",
        "Claim your reward by providing account details."
    ]
    safe_texts = [
        "Hello, this is a reminder for your appointment tomorrow at 10 AM.",
        "Your electricity bill is due next week. Please check your account online.",
        "Hi, I will visit you on Sunday. Call me if you need anything.",
        "Package delivery scheduled today between 2 and 4 pm. Keep your phone ready.",
        "This is customer service confirming your recent order, tracking ID 12345.",
        "Could you please confirm your address for delivery?",
        "Reminder: meeting rescheduled to 3 PM tomorrow.",
        "Your table reservation is confirmed for tonight."
    ]
    rows = []
    for t in scam_texts:
        rows.append({"text": t, "label": 1})
    for t in safe_texts:
        rows.append({"text": t, "label": 0})
    # amplify
    df = pd.DataFrame(rows)
    df = pd.concat([df]*50, ignore_index=True)  # ~800 rows
    df.to_csv(DATA_CSV, index=False)
    print("[TRAINER] Wrote synthetic dataset to", DATA_CSV)
    return DATA_CSV

def train_and_save():
    if not DATA_CSV.exists():
        generate_synthetic_dataset()
    df = pd.read_csv(DATA_CSV)
    X = df['text'].astype(str)
    y = df['label'].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    vect = TfidfVectorizer(ngram_range=(1,2), max_df=0.95)
    Xtr = vect.fit_transform(X_train)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(Xtr, y_train)
    # save bundle
    bundle = {'vectorizer': vect, 'clf': clf}
    out_path = MODELS_DIR / "tfidf_logreg.joblib"
    joblib.dump(bundle, out_path)
    print("[TRAINER] Model saved to", out_path)
    # quick eval
    acc = clf.score(vect.transform(X_test), y_test)
    print(f"[TRAINER] Validation accuracy: {acc:.3f}")

if __name__ == "__main__":
    train_and_save()
