# Very small intent classifier (rule-based). Replace with ML model if desired.

from typing import Tuple, Dict
import re

INTENT_KEYWORDS = {
    "track_shipment": ["track", "where is", "status", "container", "bl", "awb", "maersk", "dhl"],
    "eta_request": ["eta", "arrival", "estimated arrival", "arrival time"],
    "docs_required": ["documents", "doc", "what documents", "paperwork", "bill of lading", "customs"],
    "route_recommendation": ["route", "reroute", "alternative", "optimize", "delay"],
    "pricing_quote": ["price", "quote", "rate", "cost", "pricing"]
}

def detect_intent(text: str) -> Tuple[str, Dict]:
    txt = text.lower()
    # Basic matching
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            if kw in txt:
                # extract naive entity: numbers, container-like tokens
                container = None
                m = re.search(r'([A-Z]{3,4}\d{4,7})', text)
                if m:
                    container = m.group(1)
                return intent, {"container": container}
    # fallback
    return "general_query", {}
