import os
import re
from openai import AsyncOpenAI

# Using GPT-4.1-nano
MODEL = "gpt-4.1-nano"
# Pricing for GPT-4.1-nano (per 1M tokens)
COST_PER_1M_INPUT = 0.10
COST_PER_1M_OUTPUT = 0.40

_client: AsyncOpenAI | None = None


def _get_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        _client = AsyncOpenAI(api_key=os.environ["OPENAI_API_KEY"])
    return _client


def _clean_response(text: str) -> str:
    """Strip markdown code blocks to help with JSON parsing."""
    text = text.strip()
    # Remove ```json ... ``` or just ``` ... ```
    if text.startswith("```"):
        text = re.sub(r"^```(\w+)?\n", "", text)
        text = re.sub(r"\n```$", "", text)
    return text.strip()


async def chat(system: str, user: str) -> tuple[str, dict]:
    """Call OpenAI and return (content, usage_dict)."""
    client = _get_client()

    # Generate content asynchronously
    resp = await client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.7,
    )

    raw_msg = resp.choices[0].message.content or ""
    msg = _clean_response(raw_msg)

    # Calculate usage
    tokens_in = 0
    tokens_out = 0

    if resp.usage:
        tokens_in = resp.usage.prompt_tokens or 0
        tokens_out = resp.usage.completion_tokens or 0

    cost = (tokens_in * COST_PER_1M_INPUT + tokens_out * COST_PER_1M_OUTPUT) / 1_000_000

    return msg, {
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "cost_usd": round(cost, 8),
    }
