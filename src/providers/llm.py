import os

from openai import OpenAI


def get_llm_response(messages: list[dict], system_prompt: str) -> str:
    client = OpenAI(
        api_key=os.getenv("GROQ_API_KEY", ""),
        base_url="https://api.groq.com/openai/v1",
    )
    model = os.getenv("MODEL", "llama-3.1-8b-instant")
    full_messages = [{"role": "system", "content": system_prompt}] + messages
    response = client.chat.completions.create(model=model, messages=full_messages)
    return response.choices[0].message.content or ""
