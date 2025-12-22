"""Example usage of Smart Procurement AI Assistant."""

from pathlib import Path
from src.data import DataLoader
from src.models import RandomForestRiskModel, DecisionTreeRiskModel, ModelEvaluator
from src.visualization import Visualizer
from src.reporting import ReportGenerator

def main():
    """Run a simple example analysis."""
    
    print("=" * 80)
    print("Smart Procurement AI Assistant - Quick Example")
    print("=" * 80)
    
    # 1. Load data
    print("\n[1/5] Loading supplier data...")
    data_path = Path("supplier_risk_dataset.csv")
    loader = DataLoader(data_path=data_path, validate=False)
    data = loader.load_data()
    print(f"✓ Loaded {len(data)} suppliers")
    
    # 2. Prepare features
    print("\n[2/5] Preparing features...")
    X, y = loader.get_features_and_target()
    X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)
    print(f"✓ Training set: {len(X_train)} samples")
    print(f"✓ Test set: {len(X_test)} samples")
    
    # 3. Train model
    print("\n[3/5] Training Random Forest model...")
    model = RandomForestRiskModel(n_estimators=100)
    model.train(X_train, y_train)
    print("✓ Model trained successfully")
    
    # 4. Evaluate
    print("\n[4/5] Evaluating model performance...")
    results = ModelEvaluator.evaluate_model(model, X_test, y_test)
    print(f"✓ Accuracy: {results['accuracy']:.2%}")
    
    # 5. Show feature importances
    print("\n[5/5] Analyzing feature importances...")
    importances = model.get_feature_importances()
    print("\nTop 3 most important features:")
    for idx, (feature, importance) in enumerate(importances.head(3).items(), 1):
        print(f"  {idx}. {feature}: {importance:.4f}")
    
    print("\n" + "=" * 80)
    print("Example completed successfully!")
    print("=" * 80)

if __name__ == "__main__":
    main()
