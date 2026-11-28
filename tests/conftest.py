#tests/conftest.py

from collections.abc import Iterator
from Pathlib import Path
import pytest

from rift.config import get_settings


PATH_TO_TESTS = Path(__file__).resolve().parent.parent

@pytest.fixture
def return_path_to_tests() -> Iterator[Path]:
    yield PATH_TO_TESTS / "fixtures" / "sample_api"


@pytest.fixture(autouse=True)
def set_env_vars(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Set environment variables for testing."""
    monkeypatch.setenv("OPENAI_API_KEY", "test_openai_api_key")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


