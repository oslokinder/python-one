"""
Configuration management.
"""

import json
from pathlib import Path
from typing import Dict, Any


def load_config(config_path: str = None) -> Dict[str, Any]:
    """
    Load configuration from JSON file.

    Args:
        config_path: Path to config file

    Returns:
        Configuration dictionary
    """
    if config_path is None:
        config_path = Path(__file__).parent.parent.parent / "data" / "config.json"

    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"default_greeting": "hello", "default_name": "World"}
