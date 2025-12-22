"""Unit tests for data loader module."""

import pytest
import pandas as pd
from pathlib import Path
import tempfile

from src.data import DataLoader
from src.config import config


@pytest.fixture
def sample_csv(tmp_path):
    """Create a sample CSV file for testing."""
    data = """Supplier_ID,Cost_Index,Quality_Score,Delivery_Reliability,ESG_Score,Financial_Stability,Overall_Risk
S1,0.93,6,93,8,3,Medium
S2,1.3,9,97,5,7,Low
S3,0.91,8,65,8,5,Medium
S4,1.44,8,63,7,9,Low
S5,1.37,6,64,4,9,High"""
    
    csv_path = tmp_path / "test_data.csv"
    csv_path.write_text(data)
    return csv_path


@pytest.fixture
def invalid_csv(tmp_path):
    """Create an invalid CSV file for testing."""
    data = """Supplier_ID,Cost_Index
S1,invalid_value
S2,1.3"""
    
    csv_path = tmp_path / "invalid_data.csv"
    csv_path.write_text(data)
    return csv_path


class TestDataLoader:
    """Test cases for DataLoader class."""
    
    def test_initialization(self, sample_csv):
        """Test DataLoader initialization."""
        loader = DataLoader(data_path=sample_csv)
        assert loader.data_path == sample_csv
        assert loader.validate is True
        assert loader.data is None
    
    def test_load_data_success(self, sample_csv):
        """Test successful data loading."""
        loader = DataLoader(data_path=sample_csv, validate=False)
        data = loader.load_data()
        
        assert isinstance(data, pd.DataFrame)
        assert len(data) == 5
        assert 'Supplier_ID' in data.columns
        assert 'Overall_Risk' in data.columns
    
    def test_load_data_file_not_found(self):
        """Test loading non-existent file."""
        loader = DataLoader(data_path=Path("nonexistent.csv"))
        
        with pytest.raises(FileNotFoundError):
            loader.load_data()
    
    def test_get_features_and_target(self, sample_csv):
        """Test feature and target extraction."""
        loader = DataLoader(data_path=sample_csv, validate=False)
        loader.load_data()
        
        X, y = loader.get_features_and_target()
        
        assert isinstance(X, pd.DataFrame)
        assert isinstance(y, pd.Series)
        assert len(X) == 5
        assert len(y) == 5
        assert list(X.columns) == config.data.feature_columns
    
    def test_get_features_before_loading(self):
        """Test getting features before loading data."""
        loader = DataLoader()
        
        with pytest.raises(RuntimeError):
            loader.get_features_and_target()
    
    def test_clean_data(self, sample_csv):
        """Test data cleaning."""
        loader = DataLoader(data_path=sample_csv, validate=False)
        loader.load_data()
        
        cleaned_data = loader.clean_data()
        
        assert isinstance(cleaned_data, pd.DataFrame)
        assert len(cleaned_data) == 5
    
    def test_get_summary(self, sample_csv):
        """Test data summary generation."""
        loader = DataLoader(data_path=sample_csv, validate=False)
        loader.load_data()
        
        summary = loader.get_summary()
        
        assert isinstance(summary, dict)
        assert 'total_records' in summary
        assert 'total_columns' in summary
        assert summary['total_records'] == 5
