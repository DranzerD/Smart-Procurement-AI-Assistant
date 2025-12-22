import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree

DATA_PATH = Path(__file__).resolve().parents[1] / "supplier_risk_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    # Basic EDA summary
    desc = df.describe(include="all").to_string()
    (OUTPUT_DIR / "eda_summary.txt").write_text(desc, encoding="utf-8")

    # Prepare features/label
    X = df[["Cost_Index", "Quality_Score", "Delivery_Reliability", "ESG_Score", "Financial_Stability"]]
    y = df["Overall_Risk"].astype("category")

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

    # RandomForest model
    rf = RandomForestClassifier(n_estimators=300, random_state=42, class_weight="balanced")
    rf.fit(X_train, y_train)

    y_pred = rf.predict(X_test)

    # Metrics
    report = classification_report(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred, labels=sorted(y.unique()))

    metrics_text = [
        "Classification report:",
        report,
        "",
        f"Labels order: {sorted(y.unique())}",
        "Confusion matrix (rows=true, cols=pred):",
        cm.__str__()
    ]
    (OUTPUT_DIR / "model_metrics.txt").write_text("\n".join(metrics_text), encoding="utf-8")

    # Export feature importances
    importances = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
    importances.to_csv(OUTPUT_DIR / "feature_importances.csv", header=["importance"])

    # Save scored suppliers (on full dataset)
    proba = rf.predict_proba(X)
    classes = list(rf.classes_)
    proba_df = pd.DataFrame(proba, columns=[f"proba_{c}" for c in classes])
    out_df = pd.concat([df[["Supplier_ID", "Overall_Risk"]], proba_df], axis=1)
    out_df.to_csv(OUTPUT_DIR / "supplier_scores.csv", index=False)

    # Plot and save feature importance barplot
    plt.figure(figsize=(8, 5))
    sns.barplot(x=importances.values, y=importances.index, palette="viridis")
    plt.title("RandomForest Feature Importances")
    plt.xlabel("Importance")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "feature_importances.png", dpi=200)
    plt.close()

    # Decision Tree for interpretability
    dt = DecisionTreeClassifier(max_depth=4, random_state=42, class_weight="balanced")
    dt.fit(X_train, y_train)

    plt.figure(figsize=(16, 10))
    plot_tree(dt, feature_names=X.columns, class_names=dt.classes_, filled=True, rounded=True, fontsize=8)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "decision_tree.png", dpi=200)
    plt.close()

    # Confusion matrix heatmap
    labels_sorted = sorted(y.unique())
    cm_df = pd.DataFrame(cm, index=labels_sorted, columns=labels_sorted)
    plt.figure(figsize=(5, 4))
    sns.heatmap(cm_df, annot=True, fmt="d", cmap="Blues")
    plt.title("RandomForest Confusion Matrix")
    plt.ylabel("True")
    plt.xlabel("Pred")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "confusion_matrix.png", dpi=200)
    plt.close()

    print("Analysis complete. See outputs/ directory.")


if __name__ == "__main__":
    main()
