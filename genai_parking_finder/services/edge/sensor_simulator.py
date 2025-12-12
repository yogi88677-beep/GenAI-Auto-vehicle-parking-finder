
import time, requests, random
URL = 'http://localhost:8000/ingest/sensor'
FACILITY = 'lot_A'
SLOTS = ['A1','A2','A3']

print('Starting sensor simulator...')
while True:
    slot = random.choice(SLOTS)
    status = random.choice(['free','occupied'])
    payload = {
        'facility_id': FACILITY,
        'slot_id': slot,
        'status': status,
        'source': 'sensor',
        'confidence': 0.8
    }
    try:
        requests.post(URL, json=payload, timeout=2)
    except Exception as e:
        print('POST failed:', e)
    time.sleep(2)
