#tests/test_config.py

import pytest
from pydantic import ValidationError

from rift.config import Settings, get_settings


def test_settings_load_from_env() -> None:
    """
    Test if Pydantic BaseSettings reads from the env file.
    """
    settings = get_settings()
    assert settings.openai_api_key.get_secret_value() == "test_openai_api_key"
    assert settings.max_step_attempts == 3

def test_env_overrides_default(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Test if monkey patch overrides env variables at run time.
    """
    monkeypatch.setenv("RIFT_MAX_TOOL_CALLS", "5")
    monkeypatch.setenv("RIFT_MAX_STEP_ATTEMPTS", "10")
    settings = get_settings()
    assert settings.max_tool_calls == 5
    assert settings.max_step_attempts == 10


def test_missing_api_key_raises_validaton_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Test if a validation error is raised when the API key is missing.
    """
    monkeypatch.delenv("OPENAI_API_KEY")
    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_if_invalid_budget_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Test if an invalid budget is rejected.
    """
    monkeypatch.setenv("RIFT_MAX_TOOL_CALLS", "0")
    monkeypatch.setenv("RIFT_MAX_STEP_ATTEMPTS", "0")
    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_api_key_is_hidden_when_printed() -> None:
    """
    Test if the API key is hidden when the settings are printed.
    """
    settings = get_settings()
    settings_str = str(settings)
    assert "test_openai_api_key" not in settings_str