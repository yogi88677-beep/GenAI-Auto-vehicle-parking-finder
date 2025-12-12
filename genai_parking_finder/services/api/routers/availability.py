
from fastapi import APIRouter
from typing import Dict
from ..models import AvailabilityResponse, SlotStatus

STATE: Dict[str, Dict[str, str]] = {'lot_A': {'A1':'free','A2':'occupied','A3':'free'}}

router = APIRouter()

@router.get('/availability', response_model=AvailabilityResponse)
async def get_availability(facility_id: str = 'lot_A'):
    slots = [SlotStatus(slot_id=s, facility_id=facility_id, status=st, confidence=0.9) 
             for s, st in STATE.get(facility_id, {}).items()]
    return AvailabilityResponse(facility_id=facility_id, available=slots)
