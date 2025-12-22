# Quick Start Guide

## Installation

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Basic Usage

### 1. Run Full Analysis

```bash
python main.py analyze
```

This will:

- Load and validate the supplier dataset
- Train ML models
- Generate visualizations
- Create comprehensive reports
- Save all outputs to `outputs/` directory

### 2. Run with Custom Data

```bash
python main.py analyze --data your_data.csv
```

Your CSV must have these columns:

- Supplier_ID
- Cost_Index
- Quality_Score
- Delivery_Reliability
- ESG_Score
- Financial_Stability
- Overall_Risk

### 3. Use in Python Scripts

```python
from src.data import DataLoader
from src.models import RandomForestRiskModel

# Load data
loader = DataLoader()
data = loader.load_data()
X, y = loader.get_features_and_target()

# Train model
model = RandomForestRiskModel()
model.train(X, y)

# Get predictions
predictions = model.predict(X)
```

## Output Files

After running analysis, check the `outputs/` directory:

- **Reports**:
  - `eda_summary.txt` - Data statistics
  - `model_metrics.txt` - Model performance
  - `summary_findings.md` - Executive summary
- **Data**:

  - `supplier_scores.csv` - Risk scores for each supplier
  - `feature_importances.csv` - Feature rankings

- **Visualizations**:
  - `decision_tree.png` - Decision tree diagram
  - `confusion_matrix.png` - Prediction accuracy
  - `feature_importances.png` - Feature importance chart
  - `risk_distribution.png` - Risk category breakdown

## Next Steps

1. Review the analysis outputs
2. Adjust configuration in `config.json`
3. Explore the API documentation
4. Run the test suite: `pytest`

## Troubleshooting

**Problem**: `FileNotFoundError` for dataset

**Solution**: Ensure `supplier_risk_dataset.csv` is in the project root

---

**Problem**: Import errors

**Solution**: Install package: `pip install -e .`

---

For more help, see the full README.md or open an issue on GitHub.
