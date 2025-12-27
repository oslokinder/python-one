"""
Configuration management.
"""

import json
from pathlib import Path
from typing import Dict, Any, Optional, Union
import os


def load_config(config_path: Optional[Union[str, Path, os.PathLike]] = None) -> Dict[str, Any]:
    """
    Load configuration from JSON file.

    Args:
        config_path: Path to config file

    Returns:
        Configuration dictionary
    """
    if config_path is None:
        config_path = Path(__file__).parent.parent.parent / "data" / "config.json"
    else:
        # Normalize to Path for consistent handling
        config_path = Path(config_path)

    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"default_greeting": "hello", "default_name": "World"}
