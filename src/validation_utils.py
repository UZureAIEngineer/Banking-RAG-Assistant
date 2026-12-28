"""Validation helpers for project configuration and future document ingestion."""
from pathlib import Path
import yaml

REQUIRED_SECTIONS = ("project", "paths", "logging", "validation")


def load_settings(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"Configuration missing: {path}")
    with path.open("r", encoding="utf-8") as stream:
        settings = yaml.safe_load(stream)
    if not isinstance(settings, dict):
        raise ValueError("Configuration must be a YAML mapping")
    missing = [section for section in REQUIRED_SECTIONS if section not in settings]
    if missing:
        raise ValueError(f"Missing configuration sections: {missing}")
    return settings


def validate_document(path: Path, allowed_extensions: list[str], max_mb: float) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"Document missing: {path}")
    if path.suffix.lower() not in {ext.lower() for ext in allowed_extensions}:
        raise ValueError(f"Unsupported document extension: {path.suffix}")
    if max_mb <= 0:
        raise ValueError("Maximum document size must be positive")
    if path.stat().st_size > max_mb * 1024 * 1024:
        raise ValueError("Document exceeds size limit")
