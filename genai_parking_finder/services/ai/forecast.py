
from datetime import datetime, timedelta
from typing import List, Dict
import math

def forecast_availability(current_available: int, capacity: int, horizon_hours: int = 6) -> List[Dict]:
    base = current_available
    now = datetime.utcnow().replace(minute=0, second=0, microsecond=0)
    points = []
    for h in range(horizon_hours):
        demand_factor = 0.2 * math.sin((now.hour + h)/24.0 * 2*math.pi)
        est = max(0, min(capacity, int(base - demand_factor * capacity)))
        points.append({
            'timeslice': (now + timedelta(hours=h)).isoformat() + 'Z',
            'available': est,
            'confidence': 0.7
        })
    return points
