# tests/test_imports.py
import importlib

import pytest


@pytest.mark.parametrize("module", ["rift", "rift.cli", "rift.config", "rift.sandbox.base"])
def test_module_imports(module: str) -> None:
    importlib.import_module(module)