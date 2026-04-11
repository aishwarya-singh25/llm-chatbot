# llm-chatbot

A Gradio-based recipe chatbot that uses OpenAI's Chat Completions API and a local SQLite recipe database.

The app supports tool-enabled prompts and database-backed recipe retrieval to answer user questions about recipes and ingredients.

## Highlights

- Gradio web UI for chat-based recipe interactions
- OpenAI Python SDK integration with `chat.completions`
- Tool-calling pattern for structured recipe lookup
- Local SQLite database populated from `database/mock_data.json`
- `.env` support via `python-dotenv`
- Simple token budget enforcement with `src/gpt/token.py`

## Requirements

- Python 3.10 or newer
- A valid `OPENAI_API_KEY`

Dependencies are listed in `requirements.txt`:

- `openai>=2.0,<3`
- `tiktoken`
- `gradio`
- `python-dotenv`

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your OpenAI API key:

Create a `.env` file in the project root

```env
OPENAI_API_KEY=your-key-here
```

4. Initialize the recipe database:

```bash
python database/migrate_db.py
```

This creates `database/recipes.db` from `database/mock_data.json`.

5. Launch the app:

```bash
python main.py
```

Open the Gradio URL shown in the terminal (commonly `http://127.0.0.1:7860`).

## How it works

- `main.py` loads the OpenAI API key and starts a Gradio interface.
- User input is sent to the `chat()` function, which builds the conversation history.
- The app sends a chat completion request using `GPTConfig.MODEL`.
- If the model issues a tool call, `src/gpt/tools.py` resolves `get_recipe_data()` from the SQLite database.
- The tool result is appended to the conversation and the model is asked to generate the final response.

## Project structure

```
llm-chatbot/
├─ main.py
├─ README.md
├─ requirements.txt
├─ common_util/
│  ├─ app_constant.py
│  └─ gpt_config.py
├─ database/
│  ├─ migrate_db.py
│  ├─ mock_data.json
│  └─ recipes.db  # generated after migration
├─ src/
│  └─ gpt/
│     ├─ __init__.py
│     ├─ token.py
│     └─ tools.py
└─ tests/
```

## Database

The SQLite database contains recipe metadata used by the tool call flow. It is seeded from `database/mock_data.json` and stored in `database/recipes.db` after running `python database/migrate_db.py`.

## Notes

- The app currently uses `gpt-3.5-turbo` by default via `common_util/gpt_config.py`.
- You can adjust prompt settings, token budget, and model parameters in `common_util/gpt_config.py`.
- Recipe lookup is implemented in `src/gpt/tools.py`.

## License

This project is covered by the `LICENSE` file.
