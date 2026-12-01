"""Evaluation utilities matching midterm metrics."""
try:
    from sklearn.metrics import accuracy_score, f1_score, classification_report
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False


def evaluate_predictions(y_true, y_pred):
    if not SKLEARN_OK:
        acc = sum(1 for a, b in zip(y_true, y_pred) if a == b) / max(len(y_true), 1)
        return {"accuracy": round(acc, 4), "macro_f1": round(acc, 4), "report": "sklearn not installed"}
    return {
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "macro_f1": round(float(f1_score(y_true, y_pred, average="macro")), 4),
        "report": classification_report(y_true, y_pred, zero_division=0),
    }
