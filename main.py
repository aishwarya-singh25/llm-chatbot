import os
import json
import logging as log
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr

from common_util.app_constant import Constants
from common_util.gpt_config import GPTConfig
from src.gpt.tools import get_recipe_data
from src.gpt.tools import tools
from src.gpt.token import GPT_TOKENIZER_OBJ


load_dotenv()
log.basicConfig(level=log.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set in .env")

log.info(f"OpenAI API Key for {Constants.APP_NAME} loaded successfully!")
client = OpenAI(api_key=OPENAI_API_KEY)

def chat(user_input, message_history):
    if message_history is None:
        message_history = [{"role": "system", "content": GPTConfig.SYSTEM_PROMPT}]

    message_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=GPTConfig.MODEL,
        messages=message_history,
        tools=tools,
        temperature=GPTConfig.TEMPERATURE,
        max_tokens=GPTConfig.MAX_TOKENS
    )
    assistant_message = response.choices[0].message

    # Check if the model has made any tool calls
    if assistant_message.tool_calls:
        message_history.append(assistant_message)

        tool_calls = assistant_message.tool_calls[0]
        function_name = tool_calls.function.name
        arguments = json.loads(tool_calls.function.arguments)

        log.info(f"Model requested: {function_name} with arguments {arguments}")
        result = get_recipe_data(arguments["recipe_name"])
        
        message_history.append({
            "role": "tool",
            "tool_call_id": tool_calls.id,
            "content": json.dumps(result)
        })

        finally_response = client.chat.completions.create(
            model=GPTConfig.MODEL,
            messages=message_history,
            tools=tools,
            temperature=GPTConfig.TEMPERATURE,
            max_tokens=GPTConfig.MAX_TOKENS
        )
    
    else:
        finally_response = response

    reply = finally_response.choices[0].message.content
    message_history.append({"role": "assistant", "content": reply})

    GPT_TOKENIZER_OBJ.enforce_token_budget(message_history, budget=GPTConfig.TOKEN_BUDGET)
    return reply, message_history

# Gradio Interface
with gr.Blocks(title="Recipe Chatbot") as demo:
    gr.Markdown("# Recipe Information Chatbot")
    gr.Markdown("Ask me about recipes and I'll provide details from the database!")

    message_history = gr.State()

    with gr.Row():
        user_input = gr.Textbox(label="Your question", placeholder="e.g., What's in a sandwich?", scale=4)
        submit_btn = gr.Button("Ask", scale=1)

    output = gr.Textbox(label="Assistant response", interactive=False)

    submit_btn.click(chat, inputs=[user_input, message_history], outputs=[output, message_history])

if __name__ == "__main__":
    demo.launch()