
import argparse, cv2, requests, base64

parser = argparse.ArgumentParser()
parser.add_argument('--video', type=str, required=True, help='Path to image or frame source')
args = parser.parse_args()

img = cv2.imread(args.video)
_, buf = cv2.imencode('.png', img)
b64 = base64.b64encode(buf.tobytes()).decode('ascii')

payload = {
    'facility_id': 'lot_A',
    'image_b64': b64
}

resp = requests.post('http://localhost:8000/ingest/video', json=payload, timeout=5)
print('Response:', resp.status_code, resp.text[:200])
