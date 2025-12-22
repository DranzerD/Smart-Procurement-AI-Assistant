"""Main CLI application for Smart Procurement AI Assistant."""

import argparse
import sys
from pathlib import Path
from typing import Optional
import pandas as pd

from src.config import config
from src.data import DataLoader
from src.models import RandomForestRiskModel, DecisionTreeRiskModel, ModelEvaluator
from src.visualization import Visualizer
from src.reporting import ReportGenerator
from src.utils.logger import setup_logger, logger


class ProcurementAnalyzer:
    """Main analyzer orchestrating the procurement risk analysis pipeline."""
    
    def __init__(self, data_path: Optional[Path] = None, output_dir: Optional[Path] = None):
        """Initialize the analyzer.
        
        Args:
            data_path: Path to the supplier dataset
            output_dir: Directory for outputs
        """
        self.data_path = data_path
        self.output_dir = output_dir or config.paths.output_dir
        
        # Initialize components
        self.data_loader = DataLoader(data_path=data_path)
        self.visualizer = Visualizer(output_dir=self.output_dir)
        self.reporter = ReportGenerator(output_dir=self.output_dir)
        
        # Models
        self.rf_model = None
        self.dt_model = None
        
        logger.info("Initialized ProcurementAnalyzer")
    
    def run_full_analysis(self) -> None:
        """Run the complete analysis pipeline."""
        logger.info("=" * 80)
        logger.info("Starting Smart Procurement AI Analysis Pipeline")
        logger.info("=" * 80)
        
        # 1. Load and validate data
        logger.info("\n[1/7] Loading and validating data...")
        data = self.data_loader.load_data()
        data = self.data_loader.clean_data()
        
        # 2. Generate EDA summary
        logger.info("\n[2/7] Generating exploratory data analysis...")
        self.reporter.generate_eda_summary(data)
        
        # 3. Extract features and target
        logger.info("\n[3/7] Extracting features and target variable...")
        X, y = self.data_loader.get_features_and_target()
        
        # Create visualizations for EDA
        risk_dist = data['Overall_Risk'].value_counts()
        self.visualizer.plot_risk_distribution(risk_dist)
        self.visualizer.plot_correlation_matrix(X)
        self.visualizer.plot_feature_distributions(X, config.data.feature_columns)
        
        # 4. Split data
        logger.info("\n[4/7] Splitting data into train and test sets...")
        X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)
        
        # 5. Train models
        logger.info("\n[5/7] Training machine learning models...")
        
        # Random Forest
        self.rf_model = RandomForestRiskModel()
        self.rf_model.train(X_train, y_train)
        
        # Decision Tree
        self.dt_model = DecisionTreeRiskModel()
        self.dt_model.train(X_train, y_train)
        
        # 6. Evaluate models
        logger.info("\n[6/7] Evaluating model performance...")
        
        # Evaluate Random Forest
        rf_results = ModelEvaluator.evaluate_model(self.rf_model, X_test, y_test)
        
        # Generate reports for Random Forest
        self.reporter.generate_model_metrics(rf_results)
        
        # Feature importances
        importances = self.rf_model.get_feature_importances()
        self.reporter.generate_feature_importances(importances)
        self.visualizer.plot_feature_importances(importances, title="RandomForest Feature Importances")
        
        # Confusion matrix
        self.visualizer.plot_confusion_matrix(
            rf_results['confusion_matrix'],
            labels=sorted(y.unique()),
            title="RandomForest Confusion Matrix"
        )
        
        # Decision tree visualization
        self.visualizer.plot_decision_tree(
            self.dt_model.model,
            feature_names=config.data.feature_columns,
            class_names=list(self.dt_model.classes_)
        )
        
        # 7. Generate supplier scores
        logger.info("\n[7/7] Generating supplier risk scores...")
        proba = self.rf_model.predict_proba(X)
        proba_df = pd.DataFrame(
            proba,
            columns=[f"proba_{c}" for c in self.rf_model.classes_]
        )
        self.reporter.generate_supplier_scores(data, proba_df)
        
        # Generate summary findings
        self.reporter.generate_summary_findings(rf_results, importances)
        
        # Save models
        logger.info("\nSaving trained models...")
        config.paths.models_dir.mkdir(parents=True, exist_ok=True)
        self.rf_model.save_model(config.paths.models_dir / "random_forest_model.pkl")
        self.dt_model.save_model(config.paths.models_dir / "decision_tree_model.pkl")
        
        logger.info("=" * 80)
        logger.info("Analysis pipeline completed successfully!")
        logger.info(f"All outputs saved to: {self.output_dir}")
        logger.info("=" * 80)


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description="Smart Procurement AI Assistant - Supplier Risk Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run full analysis with default dataset
  python main.py analyze
  
  # Run analysis with custom dataset
  python main.py analyze --data path/to/dataset.csv
  
  # Run with custom output directory
  python main.py analyze --output ./custom_output
  
  # Enable verbose logging
  python main.py analyze --verbose
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Run supplier risk analysis')
    analyze_parser.add_argument(
        '--data',
        type=Path,
        help='Path to supplier dataset CSV file'
    )
    analyze_parser.add_argument(
        '--output',
        type=Path,
        help='Output directory for results'
    )
    analyze_parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )
    
    # Version command
    version_parser = subparsers.add_parser('version', help='Show version information')
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'version':
        from src import __version__, __author__
        print(f"Smart Procurement AI Assistant v{__version__}")
        print(f"Author: {__author__}")
        sys.exit(0)
    
    if args.command == 'analyze':
        # Setup logging
        log_level = logging.DEBUG if args.verbose else logging.INFO
        setup_logger(
            log_dir=config.paths.logs_dir,
            log_level=log_level
        )
        
        try:
            analyzer = ProcurementAnalyzer(
                data_path=args.data,
                output_dir=args.output
            )
            analyzer.run_full_analysis()
            sys.exit(0)
        except Exception as e:
            logger.error(f"Analysis failed: {str(e)}", exc_info=True)
            print(f"\nError: {str(e)}")
            sys.exit(1)


if __name__ == "__main__":
    import logging
    from typing import Optional
    main()
