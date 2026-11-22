from google import genai
from src.config import LLM_API_KEY, LLM_MODEL


def get_llm_client():
    if not LLM_API_KEY:
        raise ValueError(
            "LLM_API_KEY is missing. "
            "Check your .env file."
        )

    return genai.Client(api_key=LLM_API_KEY)


def generate_answer(
    prompt: dict,
    client
) -> str:

    response = client.models.generate_content(
        model=LLM_MODEL,
        contents=prompt["user_prompt"],
        config={
            "system_instruction": prompt["system_prompt"]
        }
    )

    return response.text