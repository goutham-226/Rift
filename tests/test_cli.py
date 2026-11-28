#tests/test_cli.py

from pathlib import Path
from typer.testing import CliRunner
from rift.cli import app

runner = CliRunner() # a headless cli runner to run tests.

def test_help_lists_runner_commands()  -> None:
    """
    Test if the help command lists the available commands.
    """
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "run" in result.output


def test_run_accepts_task_and_repo(sample_repo: Path) -> None:
    """
    Test if the run command accepts a task and a repository.
    """
    result = runner.invoke(app, ["run",  "test_task", "--repo", str(sample_repo)])
    assert result.exit_code == 0
    assert "test_task" in result.output

def test_if_missind_path_is_rejected(tmp_path: Path) -> None:
    """
    Test if the run command rejects a missing repository path.
    """
    result = runner.invoke(app, ["run", "test_task", "--repo", str(tmp_path / "NonExistent")])
    assert result.exit_code != 0