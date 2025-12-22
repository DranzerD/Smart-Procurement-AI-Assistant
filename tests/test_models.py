"""Unit tests for risk models."""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path

from src.models import RandomForestRiskModel, DecisionTreeRiskModel, ModelEvaluator


@pytest.fixture
def sample_data():
    """Create sample training data."""
    np.random.seed(42)
    
    X = pd.DataFrame({
        'Cost_Index': np.random.uniform(0.5, 1.5, 100),
        'Quality_Score': np.random.randint(1, 11, 100),
        'Delivery_Reliability': np.random.randint(50, 101, 100),
        'ESG_Score': np.random.randint(1, 11, 100),
        'Financial_Stability': np.random.randint(1, 11, 100)
    })
    
    y = pd.Series(np.random.choice(['Low', 'Medium', 'High'], 100))
    
    return X, y


class TestRandomForestRiskModel:
    """Test cases for RandomForestRiskModel."""
    
    def test_initialization(self):
        """Test model initialization."""
        model = RandomForestRiskModel(n_estimators=100)
        
        assert model.model_name == "RandomForest"
        assert model.n_estimators == 100
        assert model.is_trained is False
    
    def test_train_model(self, sample_data):
        """Test model training."""
        X, y = sample_data
        model = RandomForestRiskModel(n_estimators=10)
        
        model.train(X, y)
        
        assert model.is_trained is True
        assert model.feature_names == list(X.columns)
        assert model.classes_ is not None
    
    def test_predict_untrained(self, sample_data):
        """Test prediction on untrained model."""
        X, _ = sample_data
        model = RandomForestRiskModel()
        
        with pytest.raises(RuntimeError):
            model.predict(X)
    
    def test_predict_trained(self, sample_data):
        """Test prediction on trained model."""
        X, y = sample_data
        model = RandomForestRiskModel(n_estimators=10)
        model.train(X, y)
        
        predictions = model.predict(X)
        
        assert len(predictions) == len(X)
        assert all(pred in ['Low', 'Medium', 'High'] for pred in predictions)
    
    def test_predict_proba(self, sample_data):
        """Test probability prediction."""
        X, y = sample_data
        model = RandomForestRiskModel(n_estimators=10)
        model.train(X, y)
        
        probas = model.predict_proba(X)
        
        assert probas.shape[0] == len(X)
        assert probas.shape[1] == len(np.unique(y))
        assert np.allclose(probas.sum(axis=1), 1.0)
    
    def test_get_feature_importances(self, sample_data):
        """Test feature importance extraction."""
        X, y = sample_data
        model = RandomForestRiskModel(n_estimators=10)
        model.train(X, y)
        
        importances = model.get_feature_importances()
        
        assert isinstance(importances, pd.Series)
        assert len(importances) == len(X.columns)
        assert all(importances >= 0)
        assert np.isclose(importances.sum(), 1.0)


class TestDecisionTreeRiskModel:
    """Test cases for DecisionTreeRiskModel."""
    
    def test_initialization(self):
        """Test model initialization."""
        model = DecisionTreeRiskModel(max_depth=5)
        
        assert model.model_name == "DecisionTree"
        assert model.max_depth == 5
        assert model.is_trained is False
    
    def test_train_model(self, sample_data):
        """Test model training."""
        X, y = sample_data
        model = DecisionTreeRiskModel(max_depth=3)
        
        model.train(X, y)
        
        assert model.is_trained is True
        assert model.feature_names == list(X.columns)


class TestModelEvaluator:
    """Test cases for ModelEvaluator."""
    
    def test_split_data(self, sample_data):
        """Test data splitting."""
        X, y = sample_data
        
        X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y, test_size=0.3)
        
        assert len(X_train) + len(X_test) == len(X)
        assert len(y_train) + len(y_test) == len(y)
        assert len(X_train) == len(y_train)
        assert len(X_test) == len(y_test)
    
    def test_evaluate_model(self, sample_data):
        """Test model evaluation."""
        X, y = sample_data
        X_train, X_test, y_train, y_test = ModelEvaluator.split_data(X, y)
        
        model = RandomForestRiskModel(n_estimators=10)
        model.train(X_train, y_train)
        
        results = ModelEvaluator.evaluate_model(model, X_test, y_test)
        
        assert 'model_name' in results
        assert 'accuracy' in results
        assert 'classification_report' in results
        assert 'confusion_matrix' in results
        assert 0 <= results['accuracy'] <= 1
