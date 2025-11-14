# Mock carrier and auxiliary APIs implemented with FastAPI (same app)
from fastapi import APIRouter

router = APIRouter()

@router.get("/mock/maersk/track")
async def maersk_track(container_id: str = None):
    return {
        "provider": "Maersk",
        "container_id": container_id,
        "status": "In Transit",
        "last_port": "Singapore",
        "eta": "2025-12-05",
        "position": {"lat": 1.3521, "lon": 103.8198}
    }

@router.get("/mock/dhl/track")
async def dhl_track(awb: str = None):
    return {
        "provider": "DHL",
        "awb": awb,
        "status": "Out for delivery",
        "eta": "2025-11-30"
    }

@router.get("/mock/maps/distance")
async def maps_distance(origin: str = None, destination: str = None):
    return {"distance_km": 1234.5, "duration_hours": 48.7}

@router.get("/mock/weather/port")
async def weather_port(port: str = None):
    return {"port": port, "weather": "Clear", "disruption": False}
