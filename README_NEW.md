# 🚀 Smart Procurement AI Assistant

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/yourusername/smart-procurement-ai-assistant/graphs/commit-activity)

An enterprise-grade AI-powered supplier risk assessment and procurement optimization system leveraging machine learning to predict supplier reliability, analyze risk factors, and provide actionable insights for procurement decisions.

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Technical Details](#-technical-details)
- [Model Performance](#-model-performance)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### Core Capabilities

- **🎯 Multi-Model Risk Prediction**: Random Forest and Decision Tree models for supplier risk classification
- **📊 Comprehensive Analytics**: Automated EDA with statistical summaries and visualizations
- **🔍 Feature Importance Analysis**: Identify key drivers of supplier risk
- **📈 Interactive Visualizations**: Confusion matrices, decision trees, correlation heatmaps
- **🎨 Professional Reporting**: Automated generation of reports in multiple formats
- **⚡ Production-Ready**: Robust error handling, logging, and data validation

### Technical Highlights

- **Object-Oriented Design**: Clean, modular architecture with SOLID principles
- **Type-Safe**: Comprehensive type hints throughout the codebase
- **Well-Documented**: Extensive docstrings and inline documentation
- **Test Coverage**: Unit tests with pytest framework
- **Configurable**: JSON-based configuration management
- **CLI Interface**: Professional command-line interface with argparse
- **Logging**: Multi-level logging with file and console output

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────┐
│              Smart Procurement AI System            │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐    ┌──────────────┐              │
│  │ Data Loader  │───▶│  Validator   │              │
│  └──────────────┘    └──────────────┘              │
│         │                    │                      │
│         ▼                    ▼                      │
│  ┌─────────────────────────────────┐               │
│  │   Feature Engineering Layer     │               │
│  └─────────────────────────────────┘               │
│         │                    │                      │
│         ▼                    ▼                      │
│  ┌──────────────┐    ┌──────────────┐              │
│  │ Random Forest│    │Decision Tree │              │
│  └──────────────┘    └──────────────┘              │
│         │                    │                      │
│         └──────────┬─────────┘                      │
│                    ▼                                │
│         ┌──────────────────────┐                   │
│         │  Model Evaluator     │                   │
│         └──────────────────────┘                   │
│                    │                                │
│         ┌──────────┴──────────┐                    │
│         ▼                     ▼                     │
│  ┌─────────────┐      ┌──────────────┐             │
│  │ Visualizer  │      │Report Gen    │             │
│  └─────────────┘      └──────────────┘             │
└─────────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Standard Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/smart-procurement-ai-assistant.git
cd smart-procurement-ai-assistant

# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install package in development mode
pip install -e .
```

### Development Installation

```bash
# Install with development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/ -v --cov=src

# Format code
black src/ tests/

# Lint code
flake8 src/ tests/
```

## ⚡ Quick Start

### Running the Analysis

```bash
# Run full analysis with default dataset
python main.py analyze

# Run with custom dataset
python main.py analyze --data path/to/your/dataset.csv

# Run with custom output directory
python main.py analyze --output ./results

# Enable verbose logging
python main.py analyze --verbose
```

### Using as a Python Package

```python
from src.data import DataLoader
from src.models import RandomForestRiskModel, ModelEvaluator
from src.visualization import Visualizer

# Load data
loader = DataLoader(data_path="supplier_risk_dataset.csv")
data = loader.load_data()
X, y = loader.get_features_and_target()

# Train model
X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)
model = RandomForestRiskModel()
model.train(X_train, y_train)

# Evaluate
results = ModelEvaluator.evaluate_model(model, X_test, y_test)
print(f"Accuracy: {results['accuracy']:.2%}")

# Visualize
viz = Visualizer()
importances = model.get_feature_importances()
viz.plot_feature_importances(importances)
```

## 📁 Project Structure

```
smart-procurement-ai-assistant/
├── src/                              # Source code package
│   ├── __init__.py                   # Package initialization
│   ├── config.py                     # Configuration management
│   ├── data/                         # Data loading and processing
│   │   ├── __init__.py
│   │   └── data_loader.py
│   ├── models/                       # ML models
│   │   ├── __init__.py
│   │   └── risk_models.py
│   ├── visualization/                # Plotting and charts
│   │   ├── __init__.py
│   │   └── visualizer.py
│   ├── reporting/                    # Report generation
│   │   ├── __init__.py
│   │   └── report_generator.py
│   └── utils/                        # Utilities
│       ├── __init__.py
│       ├── logger.py
│       └── validators.py
├── scripts/                          # Standalone scripts
│   ├── analyze_suppliers.py          # Legacy analysis script
│   ├── extract_pdf_text.py           # Original PDF extractor
│   └── extract_pdf_text_enhanced.py  # Enhanced PDF extractor
├── tests/                            # Unit tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_data_loader.py
│   └── test_models.py
├── outputs/                          # Analysis outputs
│   ├── *.png                         # Visualizations
│   ├── *.csv                         # Data exports
│   ├── *.txt                         # Text reports
│   └── *.md                          # Markdown reports
├── models/                           # Saved ML models
├── logs/                             # Application logs
├── data/                             # Data directory
├── main.py                           # Main CLI application
├── setup.py                          # Package setup
├── requirements.txt                  # Production dependencies
├── requirements-dev.txt              # Development dependencies
├── .gitignore                        # Git ignore rules
├── LICENSE                           # License file
└── README.md                         # This file
```

## 🔧 Technical Details

### Data Features

The system analyzes suppliers based on five key metrics:

1. **Cost Index** (0.5 - 1.5): Relative cost compared to market average
2. **Quality Score** (1-10): Product/service quality rating
3. **Delivery Reliability** (0-100%): On-time delivery percentage
4. **ESG Score** (1-10): Environmental, Social, and Governance rating
5. **Financial Stability** (1-10): Financial health indicator

### Risk Categories

- **Low Risk**: Reliable suppliers with strong performance
- **Medium Risk**: Moderate concerns requiring monitoring
- **High Risk**: Significant issues requiring immediate attention

### Machine Learning Models

#### Random Forest Classifier

- **Estimators**: 300 trees (configurable)
- **Class Weighting**: Balanced for imbalanced datasets
- **Purpose**: Primary prediction model with high accuracy
- **Advantages**: Robust to outliers, handles non-linear relationships

#### Decision Tree Classifier

- **Max Depth**: 4 levels (configurable)
- **Purpose**: Interpretable model for stakeholder communication
- **Advantages**: Easy to visualize and explain decision logic

### Model Training Pipeline

1. **Data Validation**: Schema validation and quality checks
2. **Data Cleaning**: Missing value imputation, duplicate removal
3. **Feature Extraction**: Separation of features and target variable
4. **Train-Test Split**: Stratified split (80/20 default)
5. **Model Training**: Parallel training of RF and DT models
6. **Evaluation**: Comprehensive metrics and visualizations
7. **Model Persistence**: Serialization for production use

## 📊 Model Performance

Typical performance metrics on the supplier risk dataset:

| Metric               | Random Forest | Decision Tree |
| -------------------- | ------------- | ------------- |
| Accuracy             | ~85-90%       | ~75-80%       |
| Precision (weighted) | ~0.85         | ~0.75         |
| Recall (weighted)    | ~0.85         | ~0.75         |
| F1-Score (weighted)  | ~0.85         | ~0.75         |

_Note: Actual performance depends on dataset characteristics_

## 📈 Output Files

### Generated Reports

- `eda_summary.txt`: Comprehensive exploratory data analysis
- `model_metrics.txt`: Detailed model performance metrics
- `summary_findings.md`: Executive summary in Markdown
- `supplier_scores.csv`: Risk probabilities for each supplier
- `feature_importances.csv`: Ranked feature importance scores

### Visualizations

- `decision_tree.png`: Interpretable decision tree diagram
- `confusion_matrix.png`: Model prediction accuracy heatmap
- `feature_importances.png`: Feature importance bar chart
- `risk_distribution.png`: Risk category distribution
- `correlation_matrix.png`: Feature correlation heatmap
- `feature_distributions.png`: Distribution plots for all features

## 🛠 Configuration

Edit `src/config.py` or create a custom JSON configuration:

```json
{
  "model": {
    "random_forest_estimators": 300,
    "decision_tree_max_depth": 4,
    "test_size": 0.2,
    "random_state": 42
  },
  "data": {
    "feature_columns": [
      "Cost_Index",
      "Quality_Score",
      "Delivery_Reliability",
      "ESG_Score",
      "Financial_Stability"
    ],
    "target_column": "Overall_Risk"
  }
}
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py -v

# Run with markers
pytest -m "not slow"
```

## 📝 Logging

Logs are automatically generated with timestamps:

- **Console Output**: INFO level and above
- **File Output**: All levels in `logs/` directory
- **Format**: `YYYY-MM-DD HH:MM:SS - MODULE - LEVEL - MESSAGE`

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Standards

- Follow PEP 8 style guidelines
- Add type hints to all functions
- Write docstrings for all public methods
- Maintain test coverage above 80%
- Format code with Black
- Lint with flake8

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Your Name**

- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [yourprofile](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

## 🙏 Acknowledgments

- scikit-learn for machine learning capabilities
- pandas for data manipulation
- matplotlib & seaborn for visualizations
- The open-source community for inspiration

## 🗺 Roadmap

- [ ] Add support for real-time predictions via REST API
- [ ] Implement additional ML models (XGBoost, LightGBM)
- [ ] Create interactive dashboard with Streamlit/Dash
- [ ] Add automated model retraining pipeline
- [ ] Implement MLOps best practices
- [ ] Add support for time-series risk analysis
- [ ] Create Docker containerization
- [ ] Add cloud deployment guides (AWS, Azure, GCP)

## 📊 Use Cases

- **Supply Chain Management**: Assess and monitor supplier reliability
- **Risk Management**: Identify and mitigate procurement risks
- **Vendor Selection**: Data-driven supplier evaluation
- **ESG Compliance**: Track and improve environmental/social metrics
- **Cost Optimization**: Balance cost with quality and reliability

---

**⭐ If you find this project useful, please consider giving it a star!**

For questions or support, please open an issue on GitHub.
