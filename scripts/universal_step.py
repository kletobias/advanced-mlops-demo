"""
Simplified Universal Step Demonstration
This is a demonstration version with reduced functionality for academic presentation.
Full implementation details are proprietary.
"""

import logging
import sys
from pathlib import Path

import hydra
from omegaconf import DictConfig

# Add the parent directory to the path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dependencies.io.convert_to_csv import convert_to_csv
from dependencies.io.convert_to_dataframe import convert_to_dataframe
from dependencies.metadata.calculate_metadata import calculate_metadata

logger = logging.getLogger(__name__)

# Simplified transformation registry - demonstration only
# Production version contains 15+ transformations with medical domain specifics
DEMO_TRANSFORMATIONS = {
    "drop_columns": {
        "description": "Remove specified columns from dataset",
        "module": "dependencies.transformations.drop_description_columns",
    },
    "calculate_mean": {
        "description": "Calculate mean values for numerical columns",
        "module": "dependencies.transformations.mean_profit",
    },
    # Additional transformations removed for IP protection
}


@hydra.main(version_base=None, config_path="../configs", config_name="config")
def main(cfg: DictConfig) -> int:
    """
    Simplified demonstration of universal step pattern.

    Production version includes:
    - Dynamic transformation loading
    - Medical domain-specific algorithms
    - Advanced error handling
    - Performance optimizations
    """

    logger.info("Universal Step Demo - Academic Version")

    # Basic transformation lookup (simplified from production)
    transformation_name = cfg.get("transformations", "")

    if transformation_name not in DEMO_TRANSFORMATIONS:
        logger.error("Transformation '%s' not available in demo", transformation_name)
        logger.info(
            "Available demo transformations: %s", list(DEMO_TRANSFORMATIONS.keys())
        )
        return 1

    logger.info("Running transformation: %s", transformation_name)

    # Simplified execution flow
    try:
        # Input/output paths from config
        input_path = Path(cfg.data_versions.get("path_data_version_input", ""))
        output_path = Path(cfg.data_versions.get("path_data_version_output", ""))

        # Read input data
        df = convert_to_dataframe(input_path)
        logger.info("Loaded %d rows from %s", len(df), input_path)

        # NOTE: In production, transformations are dynamically loaded and executed
        # This demo shows the pattern without exposing the implementation
        logger.info("Transformation execution (details hidden for IP protection)")

        # Save output
        convert_to_csv(df, output_path)
        logger.info("Saved results to %s", output_path)

        # Generate metadata
        metadata_path = output_path.with_suffix(".json")
        calculate_metadata(output_path, metadata_path)

        return 0

    except Exception as e:
        logger.error("Demo transformation failed: %s", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
