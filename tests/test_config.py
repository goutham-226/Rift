#tests/test_config.py

import pytest
from pydantic import ValidationError

from rift.config import Settings, get_settings


def test_settings_load_from_env() -> None:
    settings = get_settings()
    assert settings.openai_api_key.get_secret_value() == "test_openai_api_key"
    assert settings.max_step_attempts == 3

def test_env_overrides_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("RIFT_MAX_TOOL_CALLS", "5")
    monkeypatch.setenv("RIFT_MAX_STEP_ATTEMPTS", "10")
    settings = get_settings()
    assert settings.max_tool_calls == 5
    assert settings.max_step_attempts == 10