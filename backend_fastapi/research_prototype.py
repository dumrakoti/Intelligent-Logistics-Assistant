# research_prototype.py
from .intent import detect_intent
from .prompt_orchestrator import build_prompt
from .llm_client import generate
from .api_connector import call_maersk_tracking

async def pipeline(message: str):
    intent, entities = detect_intent(message)
    api_results = []
    if intent == "track_shipment" and entities.get("container"):
        api_results.append(await call_maersk_tracking(entities["container"]))
    prompt = build_prompt(intent, message, api_results, entities)
    reply = await generate(prompt)
    return {"intent": intent, "entities": entities, "api_results": api_results, "reply": reply}
