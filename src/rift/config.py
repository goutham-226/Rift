# src/rift/config.py

from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="RIFT_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Standard OpenAI variable name, so it skips the RIFT_ prefix.
    openai_api_key: SecretStr = Field(validation_alias="OPENAI_API_KEY")

    model: str = "gpt-6-luna"
    sandbox_image: str = "rift-sandbox:dev"
    max_tool_calls: int = Field(default=60, gt=0)
    max_step_attempts: int = Field(default=3, gt=0)
    run_timeout_s: int = Field(default=900, gt=0)

    # settings for the sandbox container
    sandbox_memory_limit: str = Field(default="2g") # memory leak kills the container.
    sandbox_cpu_limit: float = Field(default=1.0, gt=0.0) # use at most one CPU core, otherwise the container can starve the host.
    sandbox_pid_limit: int = Field(default=256, gt=0) # limit the number of processes in the container, otherwise the container can starve the host.
    sandbox_network_mode: bool = Field(default=True) # allow the sandbox to access the network, otherwise it can't download packages or access APIs.
    sandbox_exec_timeout_s: int = Field(default=120, gt=0) # limit the execution time of a single command in the sandbox, otherwise a command can hang indefinitely.
    sandbox_max_output_chars: int = Field(default=10000, gt=0) # limit the number of characters in the output of a single command in the sandbox, otherwise a command can produce an unbounded amount of output.

@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]  # required fields come from env
