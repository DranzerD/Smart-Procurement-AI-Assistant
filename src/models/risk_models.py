"""Machine learning models for supplier risk prediction."""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, Dict, Any, Tuple
import joblib
import logging

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix

from ..config import config
from ..utils.logger import logger


class BaseRiskModel:
    """Base class for risk prediction models."""
    
    def __init__(self, model_name: str = "base_model"):
        """Initialize base model.
        
        Args:
            model_name: Name identifier for the model
        """
        self.model_name = model_name
        self.model = None
        self.is_trained = False
        self.feature_names = None
        self.classes_ = None
        
        logger.info(f"Initialized {self.model_name}")
    
    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> 'BaseRiskModel':
        """Train the model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            
        Returns:
            Self for method chaining
        """
        raise NotImplementedError("Subclasses must implement train()")
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Make predictions.
        
        Args:
            X: Features to predict on
            
        Returns:
            Predicted labels
            
        Raises:
            RuntimeError: If model hasn't been trained
        """
        if not self.is_trained:
            raise RuntimeError(f"{self.model_name} must be trained before making predictions")
        
        return self.model.predict(X)
    
    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        """Predict class probabilities.
        
        Args:
            X: Features to predict on
            
        Returns:
            Predicted probabilities for each class
            
        Raises:
            RuntimeError: If model hasn't been trained
        """
        if not self.is_trained:
            raise RuntimeError(f"{self.model_name} must be trained before making predictions")
        
        return self.model.predict_proba(X)
    
    def save_model(self, path: Path) -> None:
        """Save trained model to disk.
        
        Args:
            path: Path to save model
            
        Raises:
            RuntimeError: If model hasn't been trained
        """
        if not self.is_trained:
            raise RuntimeError(f"{self.model_name} must be trained before saving")
        
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, path)
        logger.info(f"Saved {self.model_name} to {path}")
    
    def load_model(self, path: Path) -> 'BaseRiskModel':
        """Load trained model from disk.
        
        Args:
            path: Path to load model from
            
        Returns:
            Self for method chaining
            
        Raises:
            FileNotFoundError: If model file doesn't exist
        """
        if not path.exists():
            raise FileNotFoundError(f"Model file not found: {path}")
        
        self.model = joblib.load(path)
        self.is_trained = True
        self.classes_ = self.model.classes_
        logger.info(f"Loaded {self.model_name} from {path}")
        
        return self


class RandomForestRiskModel(BaseRiskModel):
    """Random Forest model for supplier risk prediction."""
    
    def __init__(
        self,
        n_estimators: Optional[int] = None,
        random_state: Optional[int] = None,
        class_weight: Optional[str] = None
    ):
        """Initialize Random Forest model.
        
        Args:
            n_estimators: Number of trees in the forest
            random_state: Random seed for reproducibility
            class_weight: Class weights for handling imbalanced data
        """
        super().__init__(model_name="RandomForest")
        
        self.n_estimators = n_estimators or config.model.random_forest_estimators
        self.random_state = random_state or config.model.random_state
        self.class_weight = class_weight or config.model.class_weight
        
        self.model = RandomForestClassifier(
            n_estimators=self.n_estimators,
            random_state=self.random_state,
            class_weight=self.class_weight
        )
        
        logger.info(f"Initialized RandomForest with {self.n_estimators} estimators")
    
    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> 'RandomForestRiskModel':
        """Train the Random Forest model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            
        Returns:
            Self for method chaining
        """
        logger.info(f"Training {self.model_name} on {len(X_train)} samples...")
        
        self.feature_names = list(X_train.columns)
        self.model.fit(X_train, y_train)
        self.is_trained = True
        self.classes_ = self.model.classes_
        
        logger.info(f"{self.model_name} training completed")
        return self
    
    def get_feature_importances(self) -> pd.Series:
        """Get feature importances from trained model.
        
        Returns:
            Series of feature importances sorted in descending order
            
        Raises:
            RuntimeError: If model hasn't been trained
        """
        if not self.is_trained:
            raise RuntimeError(f"{self.model_name} must be trained to get feature importances")
        
        importances = pd.Series(
            self.model.feature_importances_,
            index=self.feature_names
        ).sort_values(ascending=False)
        
        return importances


class DecisionTreeRiskModel(BaseRiskModel):
    """Decision Tree model for supplier risk prediction and interpretability."""
    
    def __init__(
        self,
        max_depth: Optional[int] = None,
        random_state: Optional[int] = None,
        class_weight: Optional[str] = None
    ):
        """Initialize Decision Tree model.
        
        Args:
            max_depth: Maximum depth of the tree
            random_state: Random seed for reproducibility
            class_weight: Class weights for handling imbalanced data
        """
        super().__init__(model_name="DecisionTree")
        
        self.max_depth = max_depth or config.model.decision_tree_max_depth
        self.random_state = random_state or config.model.random_state
        self.class_weight = class_weight or config.model.class_weight
        
        self.model = DecisionTreeClassifier(
            max_depth=self.max_depth,
            random_state=self.random_state,
            class_weight=self.class_weight
        )
        
        logger.info(f"Initialized DecisionTree with max_depth={self.max_depth}")
    
    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> 'DecisionTreeRiskModel':
        """Train the Decision Tree model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            
        Returns:
            Self for method chaining
        """
        logger.info(f"Training {self.model_name} on {len(X_train)} samples...")
        
        self.feature_names = list(X_train.columns)
        self.model.fit(X_train, y_train)
        self.is_trained = True
        self.classes_ = self.model.classes_
        
        logger.info(f"{self.model_name} training completed")
        return self


class ModelEvaluator:
    """Evaluate and compare model performance."""
    
    @staticmethod
    def evaluate_model(
        model: BaseRiskModel,
        X_test: pd.DataFrame,
        y_test: pd.Series
    ) -> Dict[str, Any]:
        """Evaluate model performance on test data.
        
        Args:
            model: Trained model to evaluate
            X_test: Test features
            y_test: True test labels
            
        Returns:
            Dictionary containing evaluation metrics
        """
        logger.info(f"Evaluating {model.model_name}...")
        
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)
        
        # Classification report
        report = classification_report(y_test, y_pred, output_dict=True)
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred, labels=sorted(y_test.unique()))
        
        results = {
            'model_name': model.model_name,
            'accuracy': report['accuracy'],
            'classification_report': report,
            'confusion_matrix': cm,
            'predictions': y_pred,
            'probabilities': y_proba,
            'classes': model.classes_
        }
        
        logger.info(f"{model.model_name} accuracy: {report['accuracy']:.4f}")
        
        return results
    
    @staticmethod
    def split_data(
        X: pd.DataFrame,
        y: pd.Series,
        test_size: Optional[float] = None,
        random_state: Optional[int] = None,
        stratify: Optional[bool] = None
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
        """Split data into training and testing sets.
        
        Args:
            X: Features
            y: Target variable
            test_size: Proportion of data to use for testing
            random_state: Random seed for reproducibility
            stratify: Whether to stratify the split by target variable
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        test_size = test_size or config.model.test_size
        random_state = random_state or config.model.random_state
        stratify = stratify if stratify is not None else config.data.stratify_split
        
        logger.info(f"Splitting data: test_size={test_size}, stratify={stratify}")
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=test_size,
            random_state=random_state,
            stratify=y if stratify else None
        )
        
        logger.info(f"Train size: {len(X_train)}, Test size: {len(X_test)}")
        
        return X_train, X_test, y_train, y_test
