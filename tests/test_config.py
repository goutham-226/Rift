#tests/test_config.py

import pytest
from pydantic import ValidationError

from rift.config import Settings, get_settings


def test_settings_load_from_env() -> None:
    settings = get_settings()
    assert settings.openai_api_key.get_secret_value() == "test_openai_api_key"
    assert settings.max_step_attempts == 3
    