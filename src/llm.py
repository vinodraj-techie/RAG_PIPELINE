
import time
from google import genai
from google.genai import errors
from src.config import LLM_API_KEY, LLM_MODEL


def get_llm_client():

    if not LLM_API_KEY:
        raise ValueError("LLM_API_KEY is missing.")

    return genai.Client(api_key=LLM_API_KEY)


def generate_answer(prompt: dict, client) -> str:

    max_retries = 3

    for attempt in range(max_retries):

        try:
            response = client.models.generate_content(
                model=LLM_MODEL,
                contents=prompt["user_prompt"],
                config={
                    "system_instruction": prompt["system_prompt"],
                    "temperature": 0.3
                }
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except errors.APIError as e:

            # Retry only temporary server errors
            if e.code not in (429, 500, 502, 503, 504):
                raise

            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** (attempt + 1)

            print(
                f"Temporary API error: {e.code}. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)
