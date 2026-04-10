import os
import json
import logging as log
from dotenv import load_dotenv
from openai import OpenAI, APIError

from common_util.app_constant import Constants
from common_util.gpt_config import GPTConfig
from src.gpt.tools import get_recipe_from_db
from src.gpt.tools import tools
from src.gpt.token import GPT_TOKENIZER_OBJ


load_dotenv()
log.basicConfig(level=log.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set in .env")

log.info(f"OpenAI API Key for {Constants.APP_NAME} loaded successfully!")

current_model = GPTConfig.MODEL
client = OpenAI(api_key=OPENAI_API_KEY)

message = [{
    "role": "system", "content": GPTConfig.SYSTEM_PROMPT
    }]

def chat(user_input):
    global current_model, client
    message.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=current_model,
            messages=message,
            tools=tools,
            tool_choice="auto",
            temperature=GPTConfig.TEMPERATURE,
            max_tokens=GPTConfig.MAX_TOKENS
        )

        assistant_message = response.choices[0].message

        if assistant_message.tool_calls:
            tool_call = assistant_message.tool_calls[0]
            arguments = json.loads(tool_call.function.arguments)
            recipe_name = arguments["recipe_name"]

            print(f"Model requested: get_recipe_from_db with arguments {{'recipe_name': '{recipe_name}'}}")

            message.append({
                "role": "assistant",
                "content": assistant_message.content or "",
                "tool_calls": [tool_call.model_dump()]
            })

            result = get_recipe_from_db(recipe_name)
            message.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": tool_call.function.name,
                "content": json.dumps(result)
            })

            if not result:
                reply = "Recipe not found in DB."
                message.append({"role": "assistant", "content": reply})
                return reply

            response = client.chat.completions.create(
                model=current_model,
                messages=message,
                tools=tools,
                temperature=GPTConfig.TEMPERATURE,
                max_tokens=GPTConfig.MAX_TOKENS
            )
            reply = response.choices[0].message.content or ""
        else:
            reply = assistant_message.content or ""

        message.append({"role": "assistant", "content": reply})
    except:
        log.exception("Error during chat completion:")
    return reply

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in ["exit", "quit"]:
        print("Exiting chat.")
        break
    
    current_tokens = GPT_TOKENIZER_OBJ.total_tokens_used(message)
    if current_tokens >= GPTConfig.TOKEN_BUDGET:
        print("Token budget reached for this session. Cannot continue chatting.")
        break
    
    answer = chat(user_input)
    print("Assistant:", answer)

print("Total tokens used in conversation:", GPT_TOKENIZER_OBJ.total_tokens_used(message))
