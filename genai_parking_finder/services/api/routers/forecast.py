
from fastapi import APIRouter
from ..models import ForecastResponse, ForecastPoint
from ...ai.forecast import forecast_availability

router = APIRouter()

@router.get('/forecast', response_model=ForecastResponse)
async def get_forecast(facility_id: str = 'lot_A', capacity: int = 100, current_available: int = 70, hours: int = 6):
    points = forecast_availability(current_available, capacity, hours)
    return ForecastResponse(facility_id=facility_id, points=[ForecastPoint(**p) for p in points])
