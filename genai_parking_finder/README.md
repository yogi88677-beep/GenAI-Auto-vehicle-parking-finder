# GenAI Auto Vehicle Parking Finder

A reference, end-to-end project skeleton that demonstrates the architecture for a GenAI-powered parking finder: edge capture, ingestion, AI/ML processing, core APIs, forecasting, and user applications.

> ⚠️ This is a teaching/reference implementation. Some components use lightweight placeholders (e.g., mock CV, simple forecasting, local queues) so you can run without specialized hardware. Replace with production-grade services (e.g., YOLO, Kafka, IoT Hub) when deploying.

## Quick Start (Local)

```bash
# 1) Create Python env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2) Start API
uvicorn services.api.main:app --reload --port 8000

# 3) Simulate sensors & camera (in another terminal)
python services/edge/sensor_simulator.py
python services/edge/camera_ingest.py --video sample/sample_lot.png

# 4) Open the web app (simple static page)
python -m http.server 5173 -d services/webapp
# Visit http://localhost:5173
```

## Docker (optional)
A minimal `docker-compose.yml` is provided. Adapt image versions for your environment.

```bash
docker compose up -d
```

## Structure

```
genai_parking_finder/
  services/
    api/        # FastAPI core services & ingestion endpoints
    ai/         # CV spot detection (mock) + forecasting + assistant RAG
    edge/       # Sensor & camera simulators
    webapp/     # Minimal React-like web UI (static)
  database/
    schema.sql  # PostgreSQL/Timescale schema
  configs/
    grid.json   # Example slot grid for CV mapping
  sample/
    sample_lot.png  # Synthetic image for testing
```

## Replace with Production
- CV model → YOLOv8/Detectron2 served via Triton/ONNX Runtime.
- Streaming → Kafka/Event Hubs / MQTT (Azure IoT Hub).
- DB → Managed Postgres/Timescale with pgvector.
- Assistant → Real LLM with RAG over policy docs.

Created: 2025-12-12T09:17:13.126478Z
