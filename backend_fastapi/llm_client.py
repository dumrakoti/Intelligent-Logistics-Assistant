# LLM client wrapper. For demo we mock LLM response.
# Replace the `generate` function with real LLM API calls (OpenAI/HuggingFace/etc.)

import asyncio
from typing import Dict, Any

async def generate(prompt: str, max_tokens: int = 256) -> str:
    # Mocked generation: simple template that echoes / synthesizes
    await asyncio.sleep(0.05)  # simulate latency
    # Very simple heuristics to synthesize info if API results present
    if "API results" in prompt:
        # attempt to find 'status' or 'eta' in prompt text
        if "status" in prompt.lower() or "container" in prompt.lower():
            return "Mocked reply: Container is in-transit and is expected to arrive at destination as per carrier update."
        if "weather" in prompt.lower():
            return "Mocked reply: Port operations are normal; no weather disruptions reported."
    return "Mocked reply: I can help with that. Please provide the container number or AWB for real-time tracking."
