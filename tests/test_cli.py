#tests/test_cli.py

from pathlib import Path
from typer.testing import CliRunner
from rift.cli import app

runner = CliRunner() # a headless cli runner to run tests.

def test_help_lists_runner_commands()  -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "run" in result.output
    