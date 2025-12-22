"""Visualization and plotting utilities."""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional, List, Tuple
from sklearn.tree import plot_tree

from ..config import config
from ..utils.logger import logger


class Visualizer:
    """Create and save visualizations for supplier risk analysis."""
    
    def __init__(self, output_dir: Optional[Path] = None):
        """Initialize Visualizer.
        
        Args:
            output_dir: Directory to save visualizations
        """
        self.output_dir = output_dir or config.paths.output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Set default style
        sns.set_style("whitegrid")
        plt.rcParams['figure.facecolor'] = 'white'
        
        logger.info(f"Initialized Visualizer with output directory: {self.output_dir}")
    
    def plot_feature_importances(
        self,
        importances: pd.Series,
        title: str = "Feature Importances",
        filename: str = "feature_importances.png"
    ) -> Path:
        """Plot and save feature importances.
        
        Args:
            importances: Series of feature importances
            title: Plot title
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating feature importance plot: {filename}")
        
        fig, ax = plt.subplots(figsize=config.visualization.figure_size_medium)
        
        sns.barplot(
            x=importances.values,
            y=importances.index,
            palette=config.visualization.color_palette,
            ax=ax
        )
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Importance', fontsize=12)
        ax.set_ylabel('Feature', fontsize=12)
        
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved feature importance plot to {output_path}")
        return output_path
    
    def plot_confusion_matrix(
        self,
        cm: np.ndarray,
        labels: List[str],
        title: str = "Confusion Matrix",
        filename: str = "confusion_matrix.png"
    ) -> Path:
        """Plot and save confusion matrix heatmap.
        
        Args:
            cm: Confusion matrix array
            labels: Class labels
            title: Plot title
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating confusion matrix plot: {filename}")
        
        fig, ax = plt.subplots(figsize=config.visualization.figure_size_small)
        
        cm_df = pd.DataFrame(cm, index=labels, columns=labels)
        
        sns.heatmap(
            cm_df,
            annot=True,
            fmt='d',
            cmap=config.visualization.heatmap_cmap,
            ax=ax,
            cbar_kws={'label': 'Count'}
        )
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_ylabel('True Label', fontsize=12)
        ax.set_xlabel('Predicted Label', fontsize=12)
        
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved confusion matrix to {output_path}")
        return output_path
    
    def plot_decision_tree(
        self,
        model,
        feature_names: List[str],
        class_names: List[str],
        filename: str = "decision_tree.png"
    ) -> Path:
        """Plot and save decision tree visualization.
        
        Args:
            model: Trained DecisionTreeClassifier
            feature_names: List of feature names
            class_names: List of class names
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating decision tree plot: {filename}")
        
        fig, ax = plt.subplots(figsize=config.visualization.figure_size_large)
        
        plot_tree(
            model,
            feature_names=feature_names,
            class_names=class_names,
            filled=True,
            rounded=True,
            fontsize=8,
            ax=ax
        )
        
        plt.title("Decision Tree for Supplier Risk Classification", 
                 fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved decision tree to {output_path}")
        return output_path
    
    def plot_risk_distribution(
        self,
        risk_counts: pd.Series,
        filename: str = "risk_distribution.png"
    ) -> Path:
        """Plot risk category distribution.
        
        Args:
            risk_counts: Series with risk category counts
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating risk distribution plot: {filename}")
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Bar plot
        risk_counts.plot(kind='bar', ax=ax1, color=sns.color_palette(config.visualization.color_palette, len(risk_counts)))
        ax1.set_title('Risk Category Distribution', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Risk Level', fontsize=12)
        ax1.set_ylabel('Count', fontsize=12)
        ax1.tick_params(axis='x', rotation=45)
        
        # Pie chart
        ax2.pie(risk_counts.values, labels=risk_counts.index, autopct='%1.1f%%',
                startangle=90, colors=sns.color_palette(config.visualization.color_palette, len(risk_counts)))
        ax2.set_title('Risk Category Proportion', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved risk distribution to {output_path}")
        return output_path
    
    def plot_correlation_matrix(
        self,
        data: pd.DataFrame,
        filename: str = "correlation_matrix.png"
    ) -> Path:
        """Plot correlation matrix of features.
        
        Args:
            data: DataFrame with features
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating correlation matrix plot: {filename}")
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        corr = data.corr()
        
        mask = np.triu(np.ones_like(corr, dtype=bool))
        
        sns.heatmap(
            corr,
            mask=mask,
            annot=True,
            fmt='.2f',
            cmap='coolwarm',
            center=0,
            square=True,
            linewidths=1,
            cbar_kws={"shrink": 0.8},
            ax=ax
        )
        
        ax.set_title('Feature Correlation Matrix', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved correlation matrix to {output_path}")
        return output_path
    
    def plot_feature_distributions(
        self,
        data: pd.DataFrame,
        features: List[str],
        filename: str = "feature_distributions.png"
    ) -> Path:
        """Plot distribution of each feature.
        
        Args:
            data: DataFrame containing features
            features: List of feature column names
            filename: Output filename
            
        Returns:
            Path to saved plot
        """
        logger.info(f"Creating feature distributions plot: {filename}")
        
        n_features = len(features)
        n_cols = 3
        n_rows = (n_features + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5 * n_rows))
        axes = axes.flatten() if n_features > 1 else [axes]
        
        for idx, feature in enumerate(features):
            ax = axes[idx]
            data[feature].hist(bins=30, ax=ax, color=sns.color_palette(config.visualization.color_palette)[0], edgecolor='black')
            ax.set_title(f'Distribution of {feature}', fontsize=12, fontweight='bold')
            ax.set_xlabel(feature, fontsize=10)
            ax.set_ylabel('Frequency', fontsize=10)
        
        # Hide unused subplots
        for idx in range(n_features, len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=config.visualization.dpi, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Saved feature distributions to {output_path}")
        return output_path
