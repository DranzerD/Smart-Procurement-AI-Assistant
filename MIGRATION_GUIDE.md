# 🔄 Migration Guide - From Old to New Structure

## Overview

This guide helps you transition from the old script-based approach to the new OOP architecture.

---

## Quick Comparison

### Old Way (scripts/analyze_suppliers.py)

```python
# Old: Everything in one script, procedural style
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

DATA_PATH = Path("supplier_risk_dataset.csv")
df = pd.read_csv(DATA_PATH)
X = df[["Cost_Index", "Quality_Score", ...]]
y = df["Overall_Risk"]

rf = RandomForestClassifier(n_estimators=300)
rf.fit(X_train, y_train)
```

### New Way (Using the Package)

```python
# New: Modular, reusable, type-safe
from src.data import DataLoader
from src.models import RandomForestRiskModel, ModelEvaluator

loader = DataLoader()
data = loader.load_data()
X, y = loader.get_features_and_target()

X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)
model = RandomForestRiskModel()
model.train(X_train, y_train)
```

---

## Usage Examples

### Example 1: Basic Analysis

```python
"""Run a simple analysis with the new structure."""

from src.data import DataLoader
from src.models import RandomForestRiskModel, ModelEvaluator

# Load data
loader = DataLoader(data_path="supplier_risk_dataset.csv")
data = loader.load_data()

# Get features
X, y = loader.get_features_and_target()

# Split data
X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)

# Train
model = RandomForestRiskModel(n_estimators=100)
model.train(X_train, y_train)

# Evaluate
results = ModelEvaluator.evaluate_model(model, X_test, y_test)
print(f"Accuracy: {results['accuracy']:.2%}")
```

### Example 2: Custom Configuration

```python
"""Use custom configuration."""

from pathlib import Path
from src.config import Config
from src.models import RandomForestRiskModel

# Load custom config
config = Config(config_file=Path("my_config.json"))

# Use custom settings
model = RandomForestRiskModel(
    n_estimators=config.model.random_forest_estimators,
    random_state=config.model.random_state
)
```

### Example 3: Generate Reports

```python
"""Generate comprehensive reports."""

from src.reporting import ReportGenerator
from src.data import DataLoader
from src.models import RandomForestRiskModel, ModelEvaluator

# Setup
loader = DataLoader()
data = loader.load_data()
X, y = loader.get_features_and_target()

X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)

# Train
model = RandomForestRiskModel()
model.train(X_train, y_train)

# Evaluate
results = ModelEvaluator.evaluate_model(model, X_test, y_test)

# Generate reports
reporter = ReportGenerator()
reporter.generate_eda_summary(data)
reporter.generate_model_metrics(results)

importances = model.get_feature_importances()
reporter.generate_feature_importances(importances)
reporter.generate_summary_findings(results, importances)
```

### Example 4: Create Visualizations

```python
"""Create all visualizations."""

from src.visualization import Visualizer
from src.models import DecisionTreeRiskModel

# Setup visualizer
viz = Visualizer()

# Feature importances
importances = model.get_feature_importances()
viz.plot_feature_importances(importances)

# Confusion matrix
viz.plot_confusion_matrix(
    results['confusion_matrix'],
    labels=sorted(y.unique())
)

# Risk distribution
risk_counts = data['Overall_Risk'].value_counts()
viz.plot_risk_distribution(risk_counts)

# Correlation matrix
viz.plot_correlation_matrix(X)

# Feature distributions
viz.plot_feature_distributions(X, X.columns.tolist())

# Decision tree
dt_model = DecisionTreeRiskModel()
dt_model.train(X_train, y_train)
viz.plot_decision_tree(
    dt_model.model,
    feature_names=X.columns.tolist(),
    class_names=list(dt_model.classes_)
)
```

### Example 5: Save and Load Models

```python
"""Model persistence."""

from pathlib import Path
from src.models import RandomForestRiskModel

# Train and save
model = RandomForestRiskModel()
model.train(X_train, y_train)
model.save_model(Path("models/my_model.pkl"))

# Load later
loaded_model = RandomForestRiskModel()
loaded_model.load_model(Path("models/my_model.pkl"))

# Use loaded model
predictions = loaded_model.predict(X_test)
```

### Example 6: Data Validation

```python
"""Validate and clean data."""

from src.utils import DataValidator
from src.data import DataLoader

# Setup
loader = DataLoader()
validator = DataValidator()

# Load without auto-validation
loader.validate = False
data = loader.load_data()

# Manual validation
is_valid, errors = validator.validate_dataframe(data)
if not is_valid:
    print("Validation errors:")
    for error in errors:
        print(f"  - {error}")

    # Clean the data
    data = validator.clean_dataframe(data)
    print("Data cleaned successfully")

# Get summary
summary = validator.get_data_summary(data)
print(f"Total records: {summary['total_records']}")
print(f"Risk distribution: {summary['risk_distribution']}")
```

### Example 7: Custom Logging

```python
"""Configure logging."""

import logging
from pathlib import Path
from src.utils import setup_logger

# Setup custom logger
logger = setup_logger(
    name="my_analysis",
    log_dir=Path("my_logs"),
    log_level=logging.DEBUG,
    console_output=True
)

# Use logger
logger.info("Starting analysis...")
logger.debug("Debug information")
logger.warning("Warning message")
logger.error("Error occurred")
```

### Example 8: Full Pipeline (Equivalent to old script)

```python
"""Complete analysis pipeline - replaces old analyze_suppliers.py."""

from main import ProcurementAnalyzer

# This does everything the old script did, but better!
analyzer = ProcurementAnalyzer()
analyzer.run_full_analysis()

# Alternatively, use CLI:
# python main.py analyze
```

---

## CLI Usage

### Old Way

```bash
# Had to modify script and run
python scripts/analyze_suppliers.py
```

### New Way

```bash
# Professional CLI with options
python main.py analyze
python main.py analyze --data custom_data.csv
python main.py analyze --output ./results --verbose
python main.py version
```

---

## Configuration

### Old Way

```python
# Hard-coded in script
DATA_PATH = Path(__file__).resolve().parents[1] / "supplier_risk_dataset.csv"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"

rf = RandomForestClassifier(n_estimators=300, random_state=42)
```

### New Way

```python
# Centralized configuration
from src.config import config

# Access settings
print(config.model.random_forest_estimators)  # 300
print(config.paths.output_dir)  # outputs/

# Or use custom config
from src.config import Config
my_config = Config(config_file="custom_config.json")
```

---

## Testing

### Old Way

```python
# No tests ❌
```

### New Way

```bash
# Comprehensive test suite ✅
pytest tests/
pytest tests/ --cov=src
pytest tests/test_models.py -v
```

---

## Package Installation

### Old Way

```bash
# Just requirements
pip install -r requirements.txt
```

### New Way

```bash
# Install as package
pip install -e .

# Now you can import from anywhere
python
>>> from src.models import RandomForestRiskModel
>>> model = RandomForestRiskModel()
```

---

## Key Benefits of New Structure

| Aspect              | Old             | New                  |
| ------------------- | --------------- | -------------------- |
| **Reusability**     | Copy-paste code | Import classes       |
| **Testing**         | None            | Comprehensive        |
| **Configuration**   | Hard-coded      | JSON/flexible        |
| **Documentation**   | Minimal         | Extensive            |
| **Type Safety**     | None            | Full type hints      |
| **Error Handling**  | Basic           | Robust               |
| **Logging**         | print()         | Professional logging |
| **Extensibility**   | Difficult       | Easy                 |
| **Maintainability** | Low             | High                 |

---

## Backward Compatibility

The old scripts still work! They're in `scripts/` folder:

- `scripts/analyze_suppliers.py` - Original analysis
- `scripts/extract_pdf_text.py` - Original PDF extractor

But we recommend using the new structure for:

- Better maintainability
- Easier testing
- More flexibility
- Professional quality

---

## Next Steps

1. **Try the example.py**: Run `python example.py` to see it in action
2. **Read the docs**: Check README_NEW.md and QUICKSTART.md
3. **Explore the code**: Browse src/ to see the architecture
4. **Run tests**: Execute `pytest tests/` to see test coverage
5. **Use the CLI**: Try `python main.py analyze --help`

---

## Common Tasks

### "I want to change the number of trees"

```python
# Old: Edit script, find the line, change it
# New:
model = RandomForestRiskModel(n_estimators=500)
# Or edit config.json
```

### "I want to add a new feature"

```python
# Old: Modify multiple places in script
# New: Update config.data.feature_columns
```

### "I want to save the model"

```python
# Old: Add joblib code manually
# New:
model.save_model(Path("models/my_model.pkl"))
```

### "I want to use this in another project"

```python
# Old: Copy entire script
# New:
from src.models import RandomForestRiskModel
# Just import what you need!
```

---

## Troubleshooting

**Import errors?**

```bash
pip install -e .
```

**Config not found?**

```python
from src.config import config
config.paths.base_dir  # Check where it's looking
```

**Old outputs?**
Delete `outputs/` folder and run again.

**Want old behavior?**
Run the old scripts - they still work!

---

Enjoy your new, professional ML platform! 🚀
