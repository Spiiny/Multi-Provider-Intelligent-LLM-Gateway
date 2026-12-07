# Multi-Provider Intelligent LLM Gateway

A Python workspace for building a multi-provider LLM gateway and agent workflows with **FastAPI**, **LangChain**, and **LangGraph**.

> **Status:** Early project setup — currently includes the `uv` package scaffold (`src/new/`) and experimental FastAPI & LangChain/LangGraph scripts (`Prac/`).

## Tech Stack

- **Python:** `>=3.13` (managed with [`uv`](https://docs.astral.sh/uv/))
- **Web Framework:** FastAPI + Uvicorn
- **LLM & Agent Orchestration:** LangChain, `langchain-mistralai`, `langchain-tavily`, LangGraph
- **Configuration:** `python-dotenv` / `dotenv`

## Project Structure

```text
.
├── Prac/
│   ├── basic.py        # Commented LangChain & LangGraph practice snippets
│   ├── claude.py       # Mistral agent with email & knowledge-base tools
│   └── fast.py         # FastAPI app with X-API-Key header verification
├── src/
│   └── new/
│       └── __init__.py # Package entry point (`new:main`)
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Spiiny/Multi-Provider-Intelligent-LLM-Gateway.git
   cd Multi-Provider-Intelligent-LLM-Gateway
   ```

2. **Install dependencies with `uv`:**
   ```bash
   uv sync
   ```

3. **Configure environment variables:**
   Create a `.env` file in the project root (excluded from Git via `.gitignore`):
   ```env
   MISTRAL_API_KEY=your_mistral_api_key
   ```

## Usage

- **Run the package entry point:**
  ```bash
  uv run new
  ```

- **Run the LangChain tool-calling agent script:**
  ```bash
  uv run python Prac/claude.py
  ```

- **Run the FastAPI practice server:**
  ```bash
  uv run uvicorn Prac.fast:app --reload
  ```
  Then test the protected `/main` endpoint with an `X-API-Key` header.
