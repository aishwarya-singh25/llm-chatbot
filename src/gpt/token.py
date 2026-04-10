import tiktoken
from common_util.gpt_config import GPTConfig

class ChatGPTTokenizer:
    def __init__(self, model: str = GPTConfig.MODEL):
        self.model = model
        try:
            self.encoding = tiktoken.encoding_for_model(model)
        except Exception:
            self.encoding = tiktoken.get_encoding("cl100k_base")
        self.token_budget = GPTConfig.TOKEN_BUDGET

    def count_tokens(self, text: str) -> int:
        if text is None:
            return 0
        return len(self.encoding.encode(text))

    def count_message_tokens(self, message: dict) -> int:
        if not isinstance(message, dict):
            return 0

        tokens = 4 if self.model.startswith("gpt-3.5") else 3

        if "role" in message:
            tokens += self.count_tokens(message["role"])

        if "content" in message and message["content"] is not None:
            tokens += self.count_tokens(message["content"])

        if "name" in message and message["name"] is not None:
            tokens += self.count_tokens(message["name"])
            tokens -= 1

        if "tool_calls" in message and isinstance(message["tool_calls"], list):
            for tool_call in message["tool_calls"]:
                if "function" in tool_call:
                    func = tool_call["function"]
                    if "name" in func and func["name"] is not None:
                        tokens += self.count_tokens(func["name"])
                    if "arguments" in func and func["arguments"] is not None:
                        tokens += self.count_tokens(func["arguments"])

        if "function_call" in message and isinstance(message["function_call"], dict):
            function_call = message["function_call"]
            if "name" in function_call and function_call["name"] is not None:
                tokens += self.count_tokens(function_call["name"])
            if "arguments" in function_call and function_call["arguments"] is not None:
                tokens += self.count_tokens(function_call["arguments"])

        return tokens

    def total_tokens_used(self, messages: list) -> int:
        try:
            total = sum(self.count_message_tokens(msg) for msg in messages)
            return total + 2
        except Exception:
            return 0

GPT_TOKENIZER_OBJ = ChatGPTTokenizer()