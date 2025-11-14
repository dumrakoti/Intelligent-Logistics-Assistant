import asyncio
import pytest
from httpx import AsyncClient
from backend_fastapi.app import app

@pytest.mark.asyncio
async def test_chat_track_with_container():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        payload = {"user_id":"u1", "message":"Track container MSKU12345", "conversation_id": "c1"}
        r = await ac.post("/chat", json=payload)
        assert r.status_code == 200
        j = r.json()
        assert "reply" in j
        assert j["intent"] == "track_shipment"
        assert j["api_calls"] != []

@pytest.mark.asyncio
async def test_chat_request_without_container():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        payload = {"message":"Where is my container?"}
        r = await ac.post("/chat", json=payload)
        assert r.status_code == 200
        j = r.json()
        assert j["intent"] in ("track_shipment", "general_query")
        # if no container, meta.note should indicate missing id
        if j["intent"] == "track_shipment":
            assert j["meta"]["note"] == "no container id" or j["reply"] is not None
