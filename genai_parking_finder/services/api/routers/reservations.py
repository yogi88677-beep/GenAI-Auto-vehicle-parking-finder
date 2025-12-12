
from fastapi import APIRouter
from ..models import ReservationRequest, ReservationResponse

router = APIRouter()
RESERVATIONS = []

@router.post('/reservations', response_model=ReservationResponse)
async def create_reservation(req: ReservationRequest):
    rid = len(RESERVATIONS)+1
    RESERVATIONS.append({"id": rid, "slot_id": req.slot_id, "user_id": req.user_id, "status": "held"})
    return ReservationResponse(reservation_id=rid, slot_id=req.slot_id, status='held')
