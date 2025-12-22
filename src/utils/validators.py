"""Data validation utilities."""

import pandas as pd
import numpy as np
from typing import List, Dict, Optional, Tuple
from pathlib import Path


class DataValidator:
    """Validate and preprocess supplier risk data."""
    
    def __init__(self, required_columns: Optional[List[str]] = None):
        """Initialize validator.
        
        Args:
            required_columns: List of required column names
        """
        self.required_columns = required_columns or [
            "Supplier_ID", "Cost_Index", "Quality_Score",
            "Delivery_Reliability", "ESG_Score", 
            "Financial_Stability", "Overall_Risk"
        ]
    
    def validate_dataframe(self, df: pd.DataFrame) -> Tuple[bool, List[str]]:
        """Validate dataframe structure and content.
        
        Args:
            df: DataFrame to validate
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Check for required columns
        missing_cols = set(self.required_columns) - set(df.columns)
        if missing_cols:
            errors.append(f"Missing required columns: {missing_cols}")
        
        # Check for empty dataframe
        if df.empty:
            errors.append("DataFrame is empty")
            return False, errors
        
        # Validate data types and ranges
        if 'Cost_Index' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['Cost_Index']):
                errors.append("Cost_Index must be numeric")
            elif df['Cost_Index'].min() < 0:
                errors.append("Cost_Index contains negative values")
        
        if 'Quality_Score' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['Quality_Score']):
                errors.append("Quality_Score must be numeric")
            elif df['Quality_Score'].max() > 10 or df['Quality_Score'].min() < 0:
                errors.append("Quality_Score must be between 0 and 10")
        
        if 'Delivery_Reliability' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['Delivery_Reliability']):
                errors.append("Delivery_Reliability must be numeric")
            elif df['Delivery_Reliability'].max() > 100 or df['Delivery_Reliability'].min() < 0:
                errors.append("Delivery_Reliability must be between 0 and 100")
        
        if 'ESG_Score' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['ESG_Score']):
                errors.append("ESG_Score must be numeric")
            elif df['ESG_Score'].max() > 10 or df['ESG_Score'].min() < 0:
                errors.append("ESG_Score must be between 0 and 10")
        
        if 'Financial_Stability' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['Financial_Stability']):
                errors.append("Financial_Stability must be numeric")
            elif df['Financial_Stability'].max() > 10 or df['Financial_Stability'].min() < 0:
                errors.append("Financial_Stability must be between 0 and 10")
        
        # Check for duplicates
        if 'Supplier_ID' in df.columns:
            duplicates = df['Supplier_ID'].duplicated().sum()
            if duplicates > 0:
                errors.append(f"Found {duplicates} duplicate Supplier_IDs")
        
        # Check for missing values
        missing_values = df[self.required_columns].isnull().sum()
        if missing_values.any():
            missing_info = missing_values[missing_values > 0].to_dict()
            errors.append(f"Missing values found: {missing_info}")
        
        is_valid = len(errors) == 0
        return is_valid, errors
    
    def clean_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess dataframe.
        
        Args:
            df: DataFrame to clean
            
        Returns:
            Cleaned DataFrame
        """
        df_clean = df.copy()
        
        # Remove duplicates based on Supplier_ID
        if 'Supplier_ID' in df_clean.columns:
            df_clean = df_clean.drop_duplicates(subset=['Supplier_ID'], keep='first')
        
        # Handle missing values
        # For numeric columns, fill with median
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df_clean[col].isnull().any():
                df_clean[col].fillna(df_clean[col].median(), inplace=True)
        
        # For categorical columns, fill with mode
        categorical_cols = df_clean.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df_clean[col].isnull().any():
                df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
        
        return df_clean
    
    def get_data_summary(self, df: pd.DataFrame) -> Dict:
        """Generate summary statistics for the dataset.
        
        Args:
            df: DataFrame to summarize
            
        Returns:
            Dictionary containing summary statistics
        """
        summary = {
            'total_records': len(df),
            'total_columns': len(df.columns),
            'missing_values': df.isnull().sum().to_dict(),
            'numeric_summary': df.describe().to_dict(),
            'data_types': df.dtypes.astype(str).to_dict()
        }
        
        # Add risk distribution if Overall_Risk column exists
        if 'Overall_Risk' in df.columns:
            summary['risk_distribution'] = df['Overall_Risk'].value_counts().to_dict()
        
        return summary
