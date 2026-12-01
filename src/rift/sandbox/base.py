#rift/sandbox/base.py

"""
The SandBox interface: everything that can be run in a sandbox should implement this interface.

Each Child of the clas is a new sanbox,
this helps us to test our Agentic loop without ever starting a new container.
"""

from abc import ABC, abstractmethod
from types import TracebackType
from typing import Self

from pydantic import BaseModel, ConfigDict

class SandBoxError(Exception):
    """Base class for all sandbox errors."""
    pass

class ExecResult(BaseModel):
    """
    The result of executing a command in the sandbox.
    Retuns the exit code, stdout, stderr, and whether the command timed out 
    for every execution in the sandbox. The duration of the command is also returned if available.
    """
    model_config = ConfigDict(extra="forbid")
    exit_code: int
    stdout: str
    stderr: str
    timed_out: bool = False
    duration_s: float | None = None

    @property
    def success(self) -> bool:
        """Returns True if the command was successful (exit code 0 and no timeout)."""
        return self.exit_code == 0 and not self.timed_out


     

class SandBox(ABC):
    """
    The SandBox interface: everything that can be run in a sandbox should implement this interface.
    """
    
    @abstractmethod
    async def start(self) -> Self:
        """Enter the sandbox context."""
        pass
    
    @abstractmethod
    async def exec(self, command: str, timeout_s: int | None = None) -> ExecResult:
        """
        Execute a command in the sandbox.

        Args:
            command (str): The command to execute.
            timeout_s (int | None): The maximum time to wait for the command to complete. If None, no timeout is applied.

        Returns:
            ExecResult: The result of executing the command.
        """
        pass

    @abstractmethod
    async def read_file(self, path: str) -> str:
        """
        Read a file from the sandbox.

        Args:
            path (str): The path to the file to read.
        """
        pass

    @abstractmethod
    async def write_file(self, path: str, content: str) -> None:
        """Create or overwrite a text file, creating parent folders as needed."""

    @abstractmethod
    async def diff(self) -> str:
        """Return every change since start() as a unified git diff."""

    @abstractmethod
    async def stop(self) -> None:
        """Destroy the environment. Must be safe to call more than once."""

    async def __aenter__(self) -> Self:
        await self.start()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.stop()