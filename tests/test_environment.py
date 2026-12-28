from pathlib import Path
import pytest
from src.validation_utils import load_settings, validate_document

ROOT = Path(__file__).resolve().parents[1]


def test_config_loads():
    settings = load_settings(ROOT / "config" / "settings.yaml")
    assert settings["project"]["name"] == "Banking-RAG-Assistant"


def test_missing_config_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_settings(tmp_path / "missing.yaml")


def test_document_validation(tmp_path):
    doc = tmp_path / "sample.txt"
    doc.write_text("Synthetic banking policy sample", encoding="utf-8")
    validate_document(doc, [".txt", ".md"], 1)


def test_reject_unsupported_document(tmp_path):
    doc = tmp_path / "sample.exe"
    doc.write_text("not a document", encoding="utf-8")
    with pytest.raises(ValueError):
        validate_document(doc, [".txt"], 1)
