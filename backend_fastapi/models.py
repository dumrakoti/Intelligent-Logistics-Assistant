from pydantic import BaseModel
from typing import Optional, List, Dict

class ChatRequest(BaseModel):
    user_id: Optional[str] = "anonymous"
    message: str
    conversation_id: Optional[str] = None
    context: Optional[Dict] = None

class ChatResponse(BaseModel):
    reply: str
    intent: Optional[str]
    api_calls: Optional[List[Dict]] = []
    meta: Optional[Dict] = {}
