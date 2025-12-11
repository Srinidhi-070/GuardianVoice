"""
src/evaluate.py

Quick evaluation script that can evaluate the TF-IDF joblib model and
(optionally) a saved transformer model (if present).

Usage:
    python src/evaluate.py
"""
from pathlib import Path
import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_CSV = PROJECT_ROOT / 'data' / 'scam_dataset.csv'
TFIDF_MODEL = PROJECT_ROOT / 'models' / 'classifier' / 'tfidf_logreg.joblib'


def eval_tfidf():
    if not TFIDF_MODEL.exists():
        print(f"TF-IDF model not found at {TFIDF_MODEL}. Run src/train_tfidf.py first.")
        return
    m = joblib.load(TFIDF_MODEL)
    vect = m['vectorizer']; clf = m['clf']
    df = pd.read_csv(DATA_CSV)
    X = df['text'].astype(str)
    y = df['label'].astype(int)
    Xt = vect.transform(X)
    preds = clf.predict(Xt)
    probs = clf.predict_proba(Xt)[:,1]
    print("TF-IDF Report:")
    print(classification_report(y, preds, digits=4))
    try:
        print("ROC AUC:", roc_auc_score(y, probs))
    except Exception:
        print("ROC AUC: n/a")
    print("Confusion:\n", confusion_matrix(y, preds))


def eval_transformer():
    try:
        from src.transformer_infer import get_transformer_prob
    except Exception as e:
        print("Transformer inference helper not available or model not present.")
        return
    df = pd.read_csv(DATA_CSV)
    X = df['text'].astype(str).tolist()
    y = df['label'].astype(int).tolist()
    probs = [get_transformer_prob(t) for t in X]
    preds = [1 if p>0.5 else 0 for p in probs]
    print("Transformer Report:")
    print(classification_report(y, preds, digits=4))
    try:
        print("ROC AUC:", roc_auc_score(y, probs))
    except Exception:
        print("ROC AUC: n/a")
    print("Confusion:\n", confusion_matrix(y, preds))

if __name__ == '__main__':
    if not DATA_CSV.exists():
        print(f"Dataset not found at {DATA_CSV}. Run src/data_prep.py first.")
    else:
        print("Evaluating TF-IDF model...")
        eval_tfidf()
        print('\nEvaluating transformer model (if present)...')
        eval_transformer()
