# dependencies/config_schemas/RootConfig.py
"""
Simplified configuration schema for demonstration purposes.
Production version contains 15+ transformation schemas with medical domain specifics.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from hydra.core.config_store import ConfigStore
from omegaconf import MISSING

# Basic transformation imports only (medical transformations removed for IP protection)
from dependencies.transformations.drop_description_columns import (
    DropDescriptionColumnsConfig,
)
from dependencies.transformations.mean_profit import MeanProfitConfig
from dependencies.transformations.median_profit import MedianProfitConfig


@dataclass
class IOPolicyConfig:
    """Basic I/O control for transformations"""
    READ_INPUT: bool = True
    WRITE_OUTPUT: bool = True


@dataclass
class DataVersionsConfig:
    """Simplified data versioning configuration"""
    name: str = MISSING
    data_version_input: str = "v0"
    data_version_output: str = "v1"
    description: str = "Demo transformation"


@dataclass
class SetupConfig:
    """Basic setup configuration"""
    script_base_name: str = "demo_transformation"


@dataclass
class PathsConfig:
    """Simplified paths configuration"""
    project_root: str = "."
    data: str = "./data"
    logs: str = "./logs"


@dataclass
class LoggingConfig:
    """Basic logging configuration"""
    level: int = 20  # INFO
    formatter: str = "%(asctime)s %(levelname)s:%(message)s"


@dataclass
class TransformationsConfig:
    """
    Simplified transformations configuration.
    Production version includes:
    - Medical domain algorithms
    - Advanced feature engineering
    - Complex aggregations
    All removed for IP protection.
    """
    drop_description_columns: DropDescriptionColumnsConfig | None = None
    mean_profit: MeanProfitConfig | None = None
    median_profit: MedianProfitConfig | None = None


@dataclass
class RootConfig:
    """
    Root configuration for demonstration pipeline.
    
    Production version includes:
    - 15+ transformation configurations
    - Medical domain specific parameters
    - Advanced ML experiment configurations
    - Complex orchestration settings
    
    This demo shows the pattern without exposing implementation details.
    """
    io_policy: IOPolicyConfig = field(default_factory=IOPolicyConfig)
    data_versions: DataVersionsConfig = field(default_factory=DataVersionsConfig)
    setup: SetupConfig = field(default_factory=SetupConfig)
    paths: PathsConfig = field(default_factory=PathsConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)
    transformations: TransformationsConfig = field(default_factory=TransformationsConfig)
    
    # Simplified parameters
    cmd_python: str = "python"
    universal_step_script: str = "./scripts/universal_step.py"
    

# Register configuration with Hydra
cs = ConfigStore.instance()
cs.store(name="base_config", node=RootConfig)