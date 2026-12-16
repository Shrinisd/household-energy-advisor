
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


# Get project directory
BASE_DIR = Path(__file__).resolve().parent

# Load API key from project .env
load_dotenv(BASE_DIR / ".env", override=False)

MODEL_NAME = "openai/gpt-oss-120b"


def get_groq_client():

    # Read API key when the function is called
    load_dotenv(BASE_DIR / ".env", override=False)

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please configure your .env file."
        )

    return Groq(api_key=api_key)


def analyze_energy_usage(summary, daily_usage, peak_days):

    client = get_groq_client()

    # Load external AI prompt
    prompt_path = BASE_DIR / "prompts" / "usage_analysis.txt"

    if not prompt_path.exists():
        raise FileNotFoundError(
            "Usage analysis prompt was not found."
        )

    system_prompt = prompt_path.read_text()

    # Prepare compact data
    compact_data = {
        "summary": summary,
        "peak_days": peak_days.to_dict(orient="records"),
        "recent_daily_usage": daily_usage.tail(14).to_dict(
            orient="records"
        )
    }

    user_prompt = f"""
Analyze the following household energy data.

DATA:
{compact_data}

Provide:

1. Overall electricity consumption pattern.
2. Important observations and unusual usage.
3. Possible reasons for high consumption.
4. Exactly five practical electricity-saving tips.
5. Overall recommendation.

Use simple English.

Distinguish measured facts from estimates.
Do not invent appliance consumption or savings figures.
"""

    try:

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0.3,
            max_completion_tokens=1200
        )

        result = response.choices[0].message.content

        if not result:
            raise ValueError(
                "AI returned an empty response."
            )

        return result

    except Exception as error:

        raise RuntimeError(
            f"Groq API request failed: {error}"
        ) from error
