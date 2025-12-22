"""Data loading and preprocessing module."""

import pandas as pd
from pathlib import Path
from typing import Optional, Tuple
import logging

from ..config import config
from ..utils.validators import DataValidator
from ..utils.logger import logger


class DataLoader:
    """Handle data loading and preprocessing operations."""
    
    def __init__(self, data_path: Optional[Path] = None, validate: bool = True):
        """Initialize DataLoader.
        
        Args:
            data_path: Path to dataset CSV file
            validate: Whether to validate data upon loading
        """
        self.data_path = data_path or (config.paths.base_dir / "supplier_risk_dataset.csv")
        self.validate = validate
        self.validator = DataValidator()
        self.data: Optional[pd.DataFrame] = None
        
        logger.info(f"Initialized DataLoader with path: {self.data_path}")
    
    def load_data(self) -> pd.DataFrame:
        """Load data from CSV file.
        
        Returns:
            Loaded DataFrame
            
        Raises:
            FileNotFoundError: If data file doesn't exist
            ValueError: If data validation fails
        """
        if not self.data_path.exists():
            error_msg = f"Data file not found: {self.data_path}"
            logger.error(error_msg)
            raise FileNotFoundError(error_msg)
        
        logger.info(f"Loading data from {self.data_path}")
        self.data = pd.read_csv(self.data_path)
        logger.info(f"Loaded {len(self.data)} records with {len(self.data.columns)} columns")
        
        if self.validate:
            is_valid, errors = self.validator.validate_dataframe(self.data)
            if not is_valid:
                error_msg = f"Data validation failed: {'; '.join(errors)}"
                logger.error(error_msg)
                raise ValueError(error_msg)
            logger.info("Data validation passed")
        
        return self.data
    
    def clean_data(self) -> pd.DataFrame:
        """Clean and preprocess the loaded data.
        
        Returns:
            Cleaned DataFrame
            
        Raises:
            RuntimeError: If data hasn't been loaded yet
        """
        if self.data is None:
            error_msg = "Data must be loaded before cleaning. Call load_data() first."
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        
        logger.info("Cleaning data...")
        original_size = len(self.data)
        self.data = self.validator.clean_dataframe(self.data)
        cleaned_size = len(self.data)
        
        logger.info(f"Cleaned data: {original_size} -> {cleaned_size} records")
        return self.data
    
    def get_features_and_target(
        self,
        feature_columns: Optional[list] = None,
        target_column: Optional[str] = None
    ) -> Tuple[pd.DataFrame, pd.Series]:
        """Extract features and target variable.
        
        Args:
            feature_columns: List of feature column names
            target_column: Target column name
            
        Returns:
            Tuple of (features_df, target_series)
            
        Raises:
            RuntimeError: If data hasn't been loaded yet
        """
        if self.data is None:
            error_msg = "Data must be loaded before extracting features. Call load_data() first."
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        
        feature_columns = feature_columns or config.data.feature_columns
        target_column = target_column or config.data.target_column
        
        logger.info(f"Extracting features: {feature_columns}")
        logger.info(f"Extracting target: {target_column}")
        
        X = self.data[feature_columns]
        y = self.data[target_column].astype("category")
        
        return X, y
    
    def get_summary(self) -> dict:
        """Get data summary statistics.
        
        Returns:
            Dictionary containing summary statistics
            
        Raises:
            RuntimeError: If data hasn't been loaded yet
        """
        if self.data is None:
            error_msg = "Data must be loaded before getting summary. Call load_data() first."
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        
        return self.validator.get_data_summary(self.data)
