# Smart Procurement AI Assistant – Case Study 2

This workspace completes the case activity by:

- Generating a short AI-style RFP for eco-friendly electronic sensors
- Training ML models on the provided `supplier_risk_dataset.csv`
- Producing visuals and metrics you can paste into a presentation

## What’s included

- `outputs/Smart_Procurement_AI_Assistant_Activity.txt` – extracted text from the PDF brief
- `outputs/RFP_eco_friendly_sensors.md` – short RFP (eligibility, evaluation, 5 ESG questions)
- `outputs/eda_summary.txt` – dataset stats
- `outputs/model_metrics.txt` – classification report + confusion matrix (numeric)
- `outputs/feature_importances.csv|.png` – driver importance
- `outputs/decision_tree.png` – interpretable tree
- `outputs/confusion_matrix.png` – heatmap
- `outputs/supplier_scores.csv` – per-supplier risk probabilities

## How to run (Windows PowerShell)

The Python venv is already configured.

1. Install dependencies (only first time or after changes):

```powershell
# From repo root
& ".venv/Scripts/python.exe" -m pip install -r requirements.txt
```

1. Re-extract the PDF text (optional):

```powershell
& ".venv/Scripts/python.exe" scripts/extract_pdf_text.py "Smart_Procurement_AI_Assistant_Activity.pdf" outputs/Smart_Procurement_AI_Assistant_Activity.txt
```

1. Run the analysis to regenerate outputs:

```powershell
& ".venv/Scripts/python.exe" scripts/analyze_suppliers.py
```

## Presenting

- Paste highlights from `outputs/RFP_eco_friendly_sensors.md` into your slides.
- Add `decision_tree.png`, `confusion_matrix.png`, and the top rows from `feature_importances.csv` for the ML section.
- Summarize results using `outputs/summary_findings.md` or copy as speaker notes.

## Notes

- Assumptions: Product category set to sensors; adjust the RFP wording as needed.
- You can switch the model to Decision Tree only if you prefer a tree-first explanation.
