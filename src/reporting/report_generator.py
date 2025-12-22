"""Report generation utilities."""

import pandas as pd
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime

from ..config import config
from ..utils.logger import logger


class ReportGenerator:
    """Generate analysis reports in various formats."""
    
    def __init__(self, output_dir: Optional[Path] = None):
        """Initialize ReportGenerator.
        
        Args:
            output_dir: Directory to save reports
        """
        self.output_dir = output_dir or config.paths.output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Initialized ReportGenerator with output directory: {self.output_dir}")
    
    def generate_eda_summary(
        self,
        data: pd.DataFrame,
        filename: str = "eda_summary.txt"
    ) -> Path:
        """Generate exploratory data analysis summary.
        
        Args:
            data: DataFrame to analyze
            filename: Output filename
            
        Returns:
            Path to saved report
        """
        logger.info(f"Generating EDA summary: {filename}")
        
        summary_text = []
        summary_text.append("=" * 80)
        summary_text.append("EXPLORATORY DATA ANALYSIS SUMMARY")
        summary_text.append("=" * 80)
        summary_text.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        summary_text.append("")
        
        summary_text.append("Dataset Shape:")
        summary_text.append(f"  Rows: {len(data)}")
        summary_text.append(f"  Columns: {len(data.columns)}")
        summary_text.append("")
        
        summary_text.append("Column Names:")
        for col in data.columns:
            summary_text.append(f"  - {col}")
        summary_text.append("")
        
        summary_text.append("Data Types:")
        for col, dtype in data.dtypes.items():
            summary_text.append(f"  {col}: {dtype}")
        summary_text.append("")
        
        summary_text.append("Missing Values:")
        missing = data.isnull().sum()
        for col, count in missing.items():
            pct = (count / len(data)) * 100
            summary_text.append(f"  {col}: {count} ({pct:.2f}%)")
        summary_text.append("")
        
        summary_text.append("Descriptive Statistics:")
        summary_text.append(str(data.describe(include='all')))
        summary_text.append("")
        
        if 'Overall_Risk' in data.columns:
            summary_text.append("Risk Distribution:")
            risk_dist = data['Overall_Risk'].value_counts().sort_index()
            for risk, count in risk_dist.items():
                pct = (count / len(data)) * 100
                summary_text.append(f"  {risk}: {count} ({pct:.2f}%)")
        
        summary_text.append("=" * 80)
        
        output_path = self.output_dir / filename
        output_path.write_text('\n'.join(summary_text), encoding='utf-8')
        
        logger.info(f"Saved EDA summary to {output_path}")
        return output_path
    
    def generate_model_metrics(
        self,
        evaluation_results: Dict[str, Any],
        filename: str = "model_metrics.txt"
    ) -> Path:
        """Generate model evaluation metrics report.
        
        Args:
            evaluation_results: Dictionary containing evaluation results
            filename: Output filename
            
        Returns:
            Path to saved report
        """
        logger.info(f"Generating model metrics: {filename}")
        
        report_text = []
        report_text.append("=" * 80)
        report_text.append("MODEL EVALUATION METRICS")
        report_text.append("=" * 80)
        report_text.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_text.append(f"Model: {evaluation_results['model_name']}")
        report_text.append("")
        
        report_text.append(f"Overall Accuracy: {evaluation_results['accuracy']:.4f}")
        report_text.append("")
        
        report_text.append("Classification Report:")
        report_text.append("-" * 80)
        
        clf_report = evaluation_results['classification_report']
        
        # Header
        report_text.append(f"{'Class':<15} {'Precision':<12} {'Recall':<12} {'F1-Score':<12} {'Support':<10}")
        report_text.append("-" * 80)
        
        # Per-class metrics
        for class_name, metrics in clf_report.items():
            if class_name not in ['accuracy', 'macro avg', 'weighted avg']:
                report_text.append(
                    f"{class_name:<15} {metrics['precision']:<12.4f} "
                    f"{metrics['recall']:<12.4f} {metrics['f1-score']:<12.4f} "
                    f"{int(metrics['support']):<10}"
                )
        
        report_text.append("-" * 80)
        
        # Averages
        for avg_type in ['macro avg', 'weighted avg']:
            if avg_type in clf_report:
                metrics = clf_report[avg_type]
                report_text.append(
                    f"{avg_type:<15} {metrics['precision']:<12.4f} "
                    f"{metrics['recall']:<12.4f} {metrics['f1-score']:<12.4f} "
                    f"{int(metrics['support']):<10}"
                )
        
        report_text.append("")
        report_text.append("Confusion Matrix:")
        report_text.append(f"Labels order: {list(evaluation_results['classes'])}")
        report_text.append("(rows=true, cols=predicted)")
        report_text.append(str(evaluation_results['confusion_matrix']))
        
        report_text.append("=" * 80)
        
        output_path = self.output_dir / filename
        output_path.write_text('\n'.join(report_text), encoding='utf-8')
        
        logger.info(f"Saved model metrics to {output_path}")
        return output_path
    
    def generate_supplier_scores(
        self,
        data: pd.DataFrame,
        probabilities: pd.DataFrame,
        filename: str = "supplier_scores.csv"
    ) -> Path:
        """Generate supplier risk scores CSV.
        
        Args:
            data: Original supplier data
            probabilities: Predicted probabilities
            filename: Output filename
            
        Returns:
            Path to saved report
        """
        logger.info(f"Generating supplier scores: {filename}")
        
        output_df = pd.concat([
            data[['Supplier_ID', 'Overall_Risk']].reset_index(drop=True),
            probabilities.reset_index(drop=True)
        ], axis=1)
        
        output_path = self.output_dir / filename
        output_df.to_csv(output_path, index=False)
        
        logger.info(f"Saved supplier scores to {output_path}")
        return output_path
    
    def generate_feature_importances(
        self,
        importances: pd.Series,
        filename: str = "feature_importances.csv"
    ) -> Path:
        """Save feature importances to CSV.
        
        Args:
            importances: Series of feature importances
            filename: Output filename
            
        Returns:
            Path to saved report
        """
        logger.info(f"Generating feature importances: {filename}")
        
        output_path = self.output_dir / filename
        importances.to_csv(output_path, header=['importance'])
        
        logger.info(f"Saved feature importances to {output_path}")
        return output_path
    
    def generate_summary_findings(
        self,
        evaluation_results: Dict[str, Any],
        importances: pd.Series,
        filename: str = "summary_findings.md"
    ) -> Path:
        """Generate markdown summary of key findings.
        
        Args:
            evaluation_results: Model evaluation results
            importances: Feature importances
            filename: Output filename
            
        Returns:
            Path to saved report
        """
        logger.info(f"Generating summary findings: {filename}")
        
        md_content = []
        md_content.append("# Smart Procurement AI Assistant - Analysis Summary\n")
        md_content.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        md_content.append("## Model Performance\n")
        md_content.append(f"- **Model:** {evaluation_results['model_name']}")
        md_content.append(f"- **Accuracy:** {evaluation_results['accuracy']:.2%}")
        
        clf_report = evaluation_results['classification_report']
        if 'weighted avg' in clf_report:
            md_content.append(f"- **Precision:** {clf_report['weighted avg']['precision']:.2%}")
            md_content.append(f"- **Recall:** {clf_report['weighted avg']['recall']:.2%}")
            md_content.append(f"- **F1-Score:** {clf_report['weighted avg']['f1-score']:.2%}\n")
        
        md_content.append("## Key Feature Importances\n")
        md_content.append("The following features have the most impact on supplier risk prediction:\n")
        
        for idx, (feature, importance) in enumerate(importances.head(5).items(), 1):
            md_content.append(f"{idx}. **{feature}**: {importance:.4f}")
        
        md_content.append("\n## Risk Category Performance\n")
        md_content.append("Per-class metrics:\n")
        md_content.append("| Risk Level | Precision | Recall | F1-Score |")
        md_content.append("|------------|-----------|--------|----------|")
        
        for class_name, metrics in clf_report.items():
            if class_name not in ['accuracy', 'macro avg', 'weighted avg']:
                md_content.append(
                    f"| {class_name} | {metrics['precision']:.2%} | "
                    f"{metrics['recall']:.2%} | {metrics['f1-score']:.2%} |"
                )
        
        md_content.append("\n## Recommendations\n")
        md_content.append("Based on the analysis:\n")
        md_content.append(f"1. The model achieved **{evaluation_results['accuracy']:.2%}** accuracy in predicting supplier risk levels")
        md_content.append(f"2. **{importances.index[0]}** is the most important factor (importance: {importances.iloc[0]:.4f})")
        md_content.append("3. Consider monitoring suppliers with high risk probabilities more closely")
        md_content.append("4. Use the feature importances to guide supplier evaluation criteria\n")
        
        output_path = self.output_dir / filename
        output_path.write_text('\n'.join(md_content), encoding='utf-8')
        
        logger.info(f"Saved summary findings to {output_path}")
        return output_path
