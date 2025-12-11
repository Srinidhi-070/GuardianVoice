"""
src/train_tfidf.py

Train an improved TF-IDF + Logistic Regression baseline and save to
`models/classifier/tfidf_logreg.joblib`.

Usage:
    python src/train_tfidf.py
"""
from pathlib import Path
import pandas as pd
import numpy as np
import joblib
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
from scipy.sparse import hstack

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_CSV = PROJECT_ROOT / 'data' / 'scam_dataset.csv'
OUT_DIR = PROJECT_ROOT / 'models' / 'classifier'
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PATH = OUT_DIR / 'tfidf_logreg.joblib'


def digit_ratio(text):
    if not text: return 0.0
    digits = sum(c.isdigit() for c in text)
    # normalize by word length to avoid tiny denominators
    return digits / max(1, len(text))

def otp_count(text):
    if not text: return 0
    t = text.lower()
    return t.count('otp') + t.count('one time password') + t.count('one-time password')


def build_numeric_features(series):
    return pd.DataFrame({
        'digit_ratio': series.apply(digit_ratio),
        'otp_count': series.apply(otp_count),
        'len_chars': series.str.len()
    })


if __name__ == '__main__':
    if not DATA_CSV.exists():
        print(f"Dataset not found at {DATA_CSV}. Run src/data_prep.py first.")
        raise SystemExit(1)

    df = pd.read_csv(DATA_CSV)
    X = df['text'].astype(str)
    y = df['label'].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.12, random_state=42, stratify=y)

    vect = TfidfVectorizer(ngram_range=(1,2), max_df=0.95, min_df=2)
    Xtr_text = vect.fit_transform(X_train)

    num_tr = build_numeric_features(X_train)
    Xtr = hstack([Xtr_text, num_tr.values])

    clf = LogisticRegression(max_iter=3000, solver='saga', class_weight='balanced')
    print("Training LogisticRegression on TF-IDF features + numeric features...")
    clf.fit(Xtr, y_train)

    # evaluate
    num_te = build_numeric_features(X_test)
    Xte = hstack([vect.transform(X_test), num_te.values])
    preds = clf.predict(Xte)
    probs = clf.predict_proba(Xte)[:,1]

    print("\n=== Evaluation (Test set) ===")
    print(classification_report(y_test, preds, digits=4))
    try:
        auc = roc_auc_score(y_test, probs)
    except Exception:
        auc = float('nan')
    print("ROC AUC:", auc)
    print("Confusion matrix:\n", confusion_matrix(y_test, preds))

    # save artifact bundle
    bundle = {
        'vectorizer': vect,
        'clf': clf,
    }
    joblib.dump(bundle, OUT_PATH)
    print(f"Saved TF-IDF+LR model to {OUT_PATH}")
