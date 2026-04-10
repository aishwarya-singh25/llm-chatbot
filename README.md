# llm-chatbot

A lightweight starter for building an LLM-powered chatbot. This repository demonstrates a simple architecture for an AI agent-style chatbot using OpenAI models, with support for memory, retrieval-augmented generation (RAG), observability, and evaluation workflows.

## Highlights

- AI agent pattern (high-level): planner → executor → memory
- Retrieval-Augmented Generation (RAG) friendly (store/retrieve context)
- Simple observability hooks and evaluation-ready outputs

## Assumptions

1. This is a Python project (there is a `main.py` entry point).
2. The runtime expects an OpenAI-compatible API key (environment variable `OPENAI_API_KEY`).

## Prerequisites

- Python 3.10 or newer
- An OpenAI-compatible API key (set as `OPENAI_API_KEY` in your environment)


## Quickstart

1. Create and activate a virtual environment (zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies. If the repo has a `requirements.txt` add it and run:

```bash
pip install -r requirements.txt
```

3. Provide your OpenAI API key in a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-...
```

4. Run the project (example):

```bash
python main.py
```

- parses CLI args
- loads environment/config
- instantiates the agent and memory components
- runs a conversational loop or a single request

## Project structure

Recommended layout as the project grows:

```
llm-chatbot/
├─ main.py            # CLI/runner
├─ README.md
├─ requirements.txt
├─ src/       # package
│  ├─ __init__.py
│  ├─ gpt/
│  ├─ validators/
│  ├─ agent.py        # agent planner/executor
│  ├─ memory.py       # memory store & retrieval
│  ├─ retriever.py    # RAG support
│  └─ utils.py
└─ tests/
```

## License

This project is covered by the LICENSE file in the repository.
