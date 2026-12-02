from pathlib import Path

import pytest
from pydantic import ValidationError

from ingest.config import load_settings


def test_defaults_when_env_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("APP_DATA_DIR", raising=False)
    monkeypatch.delenv("APP_MAX_UPLOAD_MB", raising=False)

    settings = load_settings()
    assert settings.app_env == "dev"
    assert settings.app_data_dir == Path("./data")
    assert settings.app_max_upload_mb == 10


def test_invalid_int_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_MAX_UPLOAD_MB", "ten")
    with pytest.raises(ValidationError):
        load_settings()


def test_non_positive_upload_limit_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_MAX_UPLOAD_MB", "0")
    with pytest.raises(ValidationError):
        load_settings()


def test_invalid_env_literal_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production_typo")
    with pytest.raises(ValidationError):
        load_settings()