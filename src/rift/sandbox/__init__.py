"""Isolated workspaces where Rift runs commands."""

from rift.sandbox.base import ExecResult, Sandbox, SandboxError
from rift.sandbox.docker_sandbox import DockerSandbox

__all__ = ["DockerSandbox", "ExecResult", "Sandbox", "SandboxError"]