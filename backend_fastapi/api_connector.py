# Handles selection of APIs and call; currently uses mock endpoints.
import httpx
from typing import Dict, Any

# endpoints for mocked APIs (local)
MAERSK_URL = "http://localhost:8000/mock/maersk/track"
DHL_URL = "http://localhost:8000/mock/dhl/track"
MAPS_URL = "http://localhost:8000/mock/maps/distance"
WEATHER_URL = "http://localhost:8000/mock/weather/port"

async def call_maersk_tracking(container_id: str) -> Dict[str,Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(MAERSK_URL, params={"container_id": container_id})
        return resp.json()

async def call_dhl_tracking(awb: str) -> Dict[str,Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(DHL_URL, params={"awb": awb})
        return resp.json()

async def call_maps_distance(origin: str, destination: str) -> Dict[str,Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(MAPS_URL, params={"origin": origin, "destination": destination})
        return resp.json()

async def call_weather(port_name: str) -> Dict[str,Any]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(WEATHER_URL, params={"port": port_name})
        return resp.json()
