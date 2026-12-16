import os
import asyncio
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BASE_URL = os.getenv(
    "HINDSIGHT_BASE_URL",
    "https://api.hindsight.ai"
)
BANK_ID = os.getenv(
    "HINDSIGHT_BANK_ID",
    "incident-response-agent"
)

if not API_KEY:
    raise ValueError("HINDSIGHT_API_KEY is missing from .env")


async def _save_async(content):
    client = Hindsight(
        base_url=BASE_URL,
        api_key=API_KEY
    )

    try:
        await client.aretain(
            bank_id=BANK_ID,
            content=content
        )
        return "Incident saved to Hindsight successfully."
    finally:
        await client.aclose()


async def _search_async(incident):
    client = Hindsight(
        base_url=BASE_URL,
        api_key=API_KEY
    )

    try:
        result = await client.arecall(
            bank_id=BANK_ID,
            query=f"Find previous incidents similar to: {incident}"
        )

        return [
            {
                "incident": memory.text,
                "source": "Hindsight"
            }
            for memory in result.results
        ]
    finally:
        await client.aclose()


def save_to_hindsight(incident, root_cause, resolution):
    content = f"""
    Incident: {incident}
    Confirmed Root Cause: {root_cause}
    Confirmed Resolution: {resolution}
    """

    return asyncio.run(_save_async(content))


def search_hindsight(incident):
    return asyncio.run(_search_async(incident))