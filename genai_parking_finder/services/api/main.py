
import base64, json, cv2, numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import availability, forecast, reservations, assistant, health
from ..ai.inference import SpotDetector

app = FastAPI(title='GenAI Parking Finder API', version='0.1')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])

app.include_router(health.router, tags=['health'])
app.include_router(availability.router, tags=['availability'])
app.include_router(forecast.router, tags=['forecast'])
app.include_router(reservations.router, tags=['reservations'])
app.include_router(assistant.router, tags=['assistant'])

from .routers.availability import STATE
import pathlib

@app.post('/ingest/sensor')
async def ingest_sensor(event: dict):
    fid = event.get('facility_id','lot_A')
    sid = event.get('slot_id')
    status = event.get('status','free')
    STATE.setdefault(fid,{})[sid] = status
    return {"ok": True}

@app.post('/ingest/video')
async def ingest_video(payload: dict):
    fid = payload.get('facility_id','lot_A')
    image_b64 = payload['image_b64']
    img_bytes = base64.b64decode(image_b64)
    img_array = np.frombuffer(img_bytes, dtype=np.uint8)
    frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    grid = json.load(open(str(pathlib.Path('configs/grid.json'))))
    det = SpotDetector(grid)
    results = det.detect(frame)
    for r in results:
        STATE.setdefault(fid,{})[r['slot_id']] = r['status']
    return {"detected": results}
