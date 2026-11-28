<h1 align="center">Rift</h1>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python&logoColor=white" alt="Python 3.14+">
  <img src="https://img.shields.io/badge/package%20manager-uv-DE5FE9?logo=uv&logoColor=white" alt="uv">
  <img src="https://img.shields.io/badge/built%20with-LangGraph-1C3C3C?logo=langchain&logoColor=white" alt="LangGraph">
  <img src="https://img.shields.io/badge/sandbox-Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/database-PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/status-early%20development-orange" alt="Status: early development">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="License: MIT"></a>
</p>

Rift is a cloud coding agent that takes a task and a target repository, then works on it inside
an isolated Docker sandbox. The agentic loop is built on LangGraph and is still under
development. For now, Rift is driven through a CLI, which is used to test the agentic workflow
locally before it moves to the cloud.

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Docker
- An OpenAI API key

## Setup

```bash
git clone https://github.com/goutham-226/Rift.git
cd Rift
uv sync
cp .env.example .env   # then set OPENAI_API_KEY
docker build -t rift-sandbox:dev sandbox/
```

## Usage

```bash
uv run rift --help
uv run rift run "add a health check endpoint" --repo fixtures/sample-api
```

## Configuration

Settings are read from the environment or a `.env` file. All variables except `OPENAI_API_KEY`
use the `RIFT_` prefix.

| Variable                 | Default            | Description                          |
| ------------------------ | ------------------ | ------------------------------------ |
| `OPENAI_API_KEY`         | (required)         | OpenAI API key                       |
| `RIFT_MODEL`             | `gpt-6-luna`       | Model used by the agent              |
| `RIFT_SANDBOX_IMAGE`     | `rift-sandbox:dev` | Docker image for the sandbox         |
| `RIFT_MAX_TOOL_CALLS`    | `60`               | Maximum tool calls per run           |
| `RIFT_MAX_STEP_ATTEMPTS` | `3`                | Retry attempts per step              |
| `RIFT_RUN_TIMEOUT_S`     | `900`              | Run timeout in seconds               |

## Development

```bash
uv run pytest        # run tests
uv run ruff check .  # lint
uv run mypy src      # type check
```

## Author

Goutham Balaji

## Use of AI

AI tools are used only to automate manual tasks in this project.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Goutham Balaji Nagarigari.
