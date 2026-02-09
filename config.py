import os
from dotenv import load_dotenv

def load_config():
    load_dotenv()

    mistral_api_key = os.getenv("MISTRAL_API_KEY")
    mistral_agent_id = os.getenv("MISTRAL_AGENT_ID")

    if not mistral_api_key or not mistral_agent_id:
        raise RuntimeError(
            "Missing MISTRAL_API_KEY or MISTRAL_AGENT_ID in .env file."
        )

    return mistral_api_key, mistral_agent_id