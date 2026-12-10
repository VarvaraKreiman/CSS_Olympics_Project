from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
VAL_DIR = BASE_DIR / "validation"

# --- Q12: Sport Mention Regex Precision ---
df_q12 = pd.read_csv(VAL_DIR / "validation_sample_q12_labeled.csv")
q12_correct = int(df_q12["manual_is_correct"].sum())
q12_total = len(df_q12)
print(f"=== Q12 Manual Validation (n={q12_total}) ===")
print(f"Overall Precision: {q12_correct / q12_total:.4f} ({q12_correct}/{q12_total})")
print(
    df_q12.groupby("assigned_label")["manual_is_correct"]
    .agg(correct="sum", total="count", precision="mean")
    .round(4)
)

# --- Q17: Newcomer Lifecycle Regex Accuracy, Macro-F1 & Confusion Matrix ---
df_q17 = pd.read_csv(VAL_DIR / "validation_sample_q17_labeled.csv")
y_true = df_q17["manual_label"].astype(str).str.strip()
y_pred = df_q17["assigned_label"].astype(str).str.strip()

labels = ["Want to try", "Started", "Quit", "Not relevant"]
cm = pd.crosstab(y_true, y_pred, rownames=["True"], colnames=["Pred"]).reindex(
    index=labels, columns=labels, fill_value=0
)

accuracy = (y_true == y_pred).mean()
print(f"\n=== Q17 Manual Validation (n={len(df_q17)}) ===")
print(f"Overall Accuracy: {accuracy:.4f} ({int((y_true == y_pred).sum())}/{len(df_q17)})\n")
print("Confusion Matrix:")
print(cm)

f1_scores = []
print("\nPer-class metrics:")
for lbl in labels:
    tp = int(cm.loc[lbl, lbl])
    fp = int(cm[lbl].sum() - tp)
    fn = int(cm.loc[lbl].sum() - tp)
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    f1_scores.append(f1)
    print(f"  {lbl:13s} | Precision: {prec:.3f} ({tp}/{tp + fp}) | Recall: {rec:.3f} ({tp}/{tp + fn}) | F1: {f1:.3f}")

print(f"\nMacro-F1: {sum(f1_scores) / len(f1_scores):.4f}")