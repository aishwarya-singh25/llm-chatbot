""" A file containing gpt configuration. """

class GPTConfig:
    GPT_ENDPOINT_FALLBACK = "https://api.openai.com/v1"
    DEFAULT_BASE_URL = "https://api.openai.com/v1"
    MODEL = "gpt-3.5-turbo"
    DEFAULT_MODEL = "gpt-3.5-turbo"
    TEMPERATURE = 0.7
    SYSTEM_PROMPT = (
        "You are a helpful assistant. Use the available tools to answer recipe questions from the local DB. "
        "When a user asks about recipe details or ingredients, call get_recipe_from_db with the most appropriate recipe name or identifying phrase. "
        "If the user does not provide the exact DB key, infer the intended recipe from the query and still call the tool. "
        "Only provide information that exists in the DB. If the recipe is not found, reply exactly: Recipe not found in DB. "
        "Do not hallucinate or invent recipe details."
    )
    MAX_TOKENS = 50
    TOKEN_BUDGET = 500

GPT_CONFIG_OBJ = GPTConfig()