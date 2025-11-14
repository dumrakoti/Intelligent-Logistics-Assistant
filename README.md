# 🚀 Intelligent Logistics Assistant — Demo (FastAPI + React + Optional Django Logs)

This repository provides a **research prototype** demonstrating a logistics assistant with:

- **FastAPI backend** (mock LLM + mock carrier APIs)
- **React frontend**
- **Optional Django logging module**
- Extension pathway to integrate **real LLMs, real carrier APIs, and RAG pipelines**

## 📦 Backend (FastAPI)

### 1. Create virtual environment & install requirements

```bash
cd backend_fastapi
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Run FastAPI server

```bash
uvicorn backend_fastapi.app:app --reload --port 8000
```

The mock APIs are available under:

```
/mock/...
```

### 3. Run backend tests

```bash
source .venv/bin/activate
pytest -q
```

## 💻 React Frontend

```bash
cd react_frontend
npm install
npm start
```

The frontend assumes the backend is running at:

```
http://localhost:8000
```

## 📚 (Optional) Django Logs Module

If you want centralized message logs:

1. Add `django_logs` app to your Django project  
2. Run migrations  
3. Create a superuser  
4. View logs via Django Admin  

## 🔌 Replacing Mock Services With Real Integrations

### ⭐ 1. Real LLM Provider

Edit:

```
backend_fastapi/llm_client.py
```

Replace the `generate()` function with calls to:

- OpenAI API  
- Anthropic API  
- HuggingFace Inference API  

Keep `prompt_orchestrator.build_prompt()` usage unchanged.

### 🚢 2. Real Carrier API Integrations

Edit:

```
backend_fastapi/api_connector.py
```

Replace mock functions with:

- Real Maersk API endpoints  
- Real DHL/ONE/Hapag-Lloyd/etc. endpoints  
- Proper token handling

### 📄 3. Add RAG (Retrieval-Augmented Generation)

For document support:

- Add a vector retrieval layer (FAISS / Chroma / Whoosh)
- Inject retrieved context into prompts via `prompt_orchestrator`

## 🧪 Example Manual Test Case

With FastAPI running:

```bash
curl -X POST "http://localhost:8000/chat"   -H "Content-Type: application/json"   -d '{"user_id":"test1", "message":"Track container MSKU12345"}'
```

### ✔ Expected Mock Response

```json
{
  "reply": "Mocked reply: Container is in-transit and is expected to arrive at destination as per carrier update.",
  "intent": "track_shipment",
  "api_calls": [
    {
      "api": "maersk",
      "params": { "container_id": "MSKU12345" }
    }
  ],
  "meta": {
    "api_results": [
      {
        "provider": "Maersk",
        "container_id": "MSKU12345",
        "status": "In Transit",
        "last_port": "Singapore",
        "eta": "2025-12-05",
        "position": { "lat": 1.3521, "lon": 103.8198 }
      }
    ]
  }
}
```

## 🧩 Extension Ideas

- Replace rule-based intent detection with trained classifier  
- Multi-agent microservice flows  
- Full RAG stack  
- Add audit logs and explainability  
