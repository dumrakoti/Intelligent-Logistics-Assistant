# Constructs prompts for the LLM synthesizer using intent + API data.
from typing import Dict, Any, List

def build_prompt(intent: str, user_message: str, api_results: List[Dict]=None, entities: Dict=None) -> str:
    parts = []
    parts.append(f"User message: {user_message}")
    parts.append(f"Detected intent: {intent}")
    if entities:
        parts.append(f"Extracted entities: {entities}")
    if api_results:
        parts.append("API results:")
        for r in api_results:
            parts.append(str(r))
    # System instruction - restrict to logistics domain
    parts.append("Respond concisely and accurately. If relying on an API result, base the answer on that data. If uncertain, say you need to check.")
    return "\n\n".join(parts)
