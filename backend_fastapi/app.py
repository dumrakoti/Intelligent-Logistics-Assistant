from fastapi import FastAPI, HTTPException
from .models import ChatRequest, ChatResponse
from .intent import detect_intent
from .prompt_orchestrator import build_prompt
from .llm_client import generate
from .api_connector import call_maersk_tracking, call_dhl_tracking, call_weather
from .mock_apis import router as mock_router

app = FastAPI(title="LLM-API Logistics Demo")

# register mock APIs
app.include_router(mock_router)

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    # 1. Intent detection
    intent, entities = detect_intent(req.message)

    api_calls = []
    api_results = []

    # 2. Decide whether to call an API
    if intent == "track_shipment":
        container = entities.get("container")
        if container:
            # call mocked Maersk
            maersk = await call_maersk_tracking(container)
            api_calls.append({"api": "maersk", "params": {"container_id": container}})
            api_results.append(maersk)
        else:
            # no container id - respond asking for it
            prompt = build_prompt(intent, req.message, api_results, entities)
            reply = await generate(prompt)
            return ChatResponse(reply=reply, intent=intent, api_calls=api_calls, meta={"note":"no container id"})
    elif intent == "eta_request":
        # placeholder: call weather + maps if needed
        prompt = build_prompt(intent, req.message, api_results, entities)
        reply = await generate(prompt)
        return ChatResponse(reply=reply, intent=intent, api_calls=api_calls)
    else:
        # fallback: general query
        prompt = build_prompt(intent, req.message, api_results, entities)
        reply = await generate(prompt)
        return ChatResponse(reply=reply, intent=intent, api_calls=api_calls)

    # 3. Build final prompt with API results and call LLM
    prompt = build_prompt(intent, req.message, api_results, entities)
    reply = await generate(prompt)
    return ChatResponse(reply=reply, intent=intent, api_calls=api_calls, meta={"api_results": api_results})
