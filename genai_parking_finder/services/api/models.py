
from pydantic import BaseModel
from typing import List, Optional, Dict

class SlotStatus(BaseModel):
    slot_id: str
    facility_id: str
    status: str
    confidence: float = 0.9
    last_update: Optional[str]

class AvailabilityResponse(BaseModel):
    facility_id: str
    available: List[SlotStatus]

class ReservationRequest(BaseModel):
    slot_id: str
    user_id: str
    minutes: int = 30

class ReservationResponse(BaseModel):
    reservation_id: int
    slot_id: str
    status: str

class ForecastPoint(BaseModel):
    timeslice: str
    available: int
    confidence: float

class ForecastResponse(BaseModel):
    facility_id: str
    points: List[ForecastPoint]

class AssistantQuery(BaseModel):
    query: str
    context: Optional[Dict] = None

class AssistantAnswer(BaseModel):
    answer: str
