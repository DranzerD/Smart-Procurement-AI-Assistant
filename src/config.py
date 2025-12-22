"""Configuration management for Smart Procurement AI Assistant."""

from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional
import json


@dataclass
class ModelConfig:
    """Machine learning model configuration."""
    
    random_forest_estimators: int = 300
    decision_tree_max_depth: int = 4
    test_size: float = 0.2
    random_state: int = 42
    class_weight: str = "balanced"


@dataclass
class DataConfig:
    """Data processing configuration."""
    
    feature_columns: List[str] = None
    target_column: str = "Overall_Risk"
    stratify_split: bool = True
    
    def __post_init__(self):
        if self.feature_columns is None:
            self.feature_columns = [
                "Cost_Index",
                "Quality_Score",
                "Delivery_Reliability",
                "ESG_Score",
                "Financial_Stability"
            ]


@dataclass
class VisualizationConfig:
    """Visualization settings."""
    
    dpi: int = 200
    figure_size_large: tuple = (16, 10)
    figure_size_medium: tuple = (8, 5)
    figure_size_small: tuple = (5, 4)
    color_palette: str = "viridis"
    heatmap_cmap: str = "Blues"


@dataclass
class PathConfig:
    """Path configuration for project."""
    
    base_dir: Path = Path(__file__).resolve().parents[1]
    data_dir: Optional[Path] = None
    output_dir: Optional[Path] = None
    models_dir: Optional[Path] = None
    logs_dir: Optional[Path] = None
    
    def __post_init__(self):
        if self.data_dir is None:
            self.data_dir = self.base_dir / "data"
        if self.output_dir is None:
            self.output_dir = self.base_dir / "outputs"
        if self.models_dir is None:
            self.models_dir = self.base_dir / "models"
        if self.logs_dir is None:
            self.logs_dir = self.base_dir / "logs"
        
        # Create directories if they don't exist
        for dir_path in [self.output_dir, self.models_dir, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)


class Config:
    """Main configuration class."""
    
    def __init__(self, config_file: Optional[Path] = None):
        """Initialize configuration.
        
        Args:
            config_file: Optional path to JSON configuration file
        """
        self.paths = PathConfig()
        self.model = ModelConfig()
        self.data = DataConfig()
        self.visualization = VisualizationConfig()
        
        if config_file and config_file.exists():
            self.load_from_file(config_file)
    
    def load_from_file(self, config_file: Path) -> None:
        """Load configuration from JSON file.
        
        Args:
            config_file: Path to configuration file
        """
        with open(config_file, 'r') as f:
            config_dict = json.load(f)
        
        if 'model' in config_dict:
            for key, value in config_dict['model'].items():
                if hasattr(self.model, key):
                    setattr(self.model, key, value)
        
        if 'data' in config_dict:
            for key, value in config_dict['data'].items():
                if hasattr(self.data, key):
                    setattr(self.data, key, value)
    
    def save_to_file(self, config_file: Path) -> None:
        """Save configuration to JSON file.
        
        Args:
            config_file: Path to save configuration
        """
        config_dict = {
            'model': {
                'random_forest_estimators': self.model.random_forest_estimators,
                'decision_tree_max_depth': self.model.decision_tree_max_depth,
                'test_size': self.model.test_size,
                'random_state': self.model.random_state,
                'class_weight': self.model.class_weight
            },
            'data': {
                'feature_columns': self.data.feature_columns,
                'target_column': self.data.target_column,
                'stratify_split': self.data.stratify_split
            },
            'visualization': {
                'dpi': self.visualization.dpi,
                'color_palette': self.visualization.color_palette,
                'heatmap_cmap': self.visualization.heatmap_cmap
            }
        }
        
        with open(config_file, 'w') as f:
            json.dump(config_dict, f, indent=4)


# Global configuration instance
config = Config()
