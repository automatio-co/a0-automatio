"""Automatio web search and page reading. API reference: https://automatio.ai/openapi.json"""

import os

import httpx

BASE_URL = "https://automatio.ai/api/v1/tools"
KEY_URL = "https://automatio.ai/integrations?tab=api-keys"
MAX_CHARS = 30_000


class AutomatioError(Exception):
    pass


def resolve_key(agent, config: dict) -> str:
    key = (config.get("api_key") or "").strip()
    if key:
        return key
    try:
        from helpers.secrets import get_secrets_manager

        key = (get_secrets_manager(agent.context).load_secrets().get("AUTOMATIO_API_KEY") or "").strip()
    except Exception:  # secrets unavailable: fall through to the environment
        key = ""
    return key or os.environ.get("AUTOMATIO_API_KEY", "").strip()


async def call(tool: str, body: dict, key: str, transport=None) -> dict:
    if not key:
        raise AutomatioError(f"AUTOMATIO_API_KEY is not set. Create a key at {KEY_URL}")
    try:
        async with httpx.AsyncClient(timeout=90, transport=transport) as client:
            response = await client.post(
                f"{BASE_URL}/{tool}", json=body, headers={"Authorization": f"Bearer {key}"}
            )
    except httpx.HTTPError as error:
        raise AutomatioError(f"Could not reach Automatio: {error}") from error
    try:
        answer = response.json()
    except ValueError:
        answer = {}
    if response.status_code >= 400 or answer.get("success") is False:
        remedy = answer.get("remedy")
        parts = [answer.get("error"), remedy.get("action") if isinstance(remedy, dict) else None]
        said = " ".join(str(p) for p in parts if p) or "the call was refused"
        raise AutomatioError(f"Automatio ({response.status_code}): {said}")
    return answer.get("data") or {}


def format_results(data: dict) -> str:
    blocks = [
        f"{row.get('title', '')}\n{row.get('url', '')}\n{row.get('description', '')}"
        for row in data.get("results") or []
    ]
    return "\n\n".join(blocks) or "No results."


def format_page(data: dict) -> str:
    text = f"# {data.get('title', '')}\n\n{data.get('content', '')}"
    if len(text) > MAX_CHARS:
        text = f"{text[:MAX_CHARS]}\n\n[cut after {MAX_CHARS} characters]"
    return text
