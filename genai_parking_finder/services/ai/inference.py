
import json
import numpy as np
import cv2
from typing import List, Dict

class SpotDetector:
    """Mock CV detector: Computes mean pixel intensity inside polygons.
    If mean > threshold, treats as occupied (simulating a car's darker color), else free.
    Replace with YOLO/Detectron model for production.
    """
    def __init__(self, grid_cfg: Dict, threshold: float = 140.0):
        self.grid = grid_cfg
        self.threshold = threshold

    def _mask_polygon(self, shape, polygon):
        mask = np.zeros(shape[:2], dtype=np.uint8)
        pts = np.array(polygon, dtype=np.int32)
        cv2.fillPoly(mask, [pts], 255)
        return mask

    def detect(self, image_bgr) -> List[Dict]:
        gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
        results = []
        for slot in self.grid['slots']:
            mask = self._mask_polygon(gray.shape, slot['polygon'])
            mean = cv2.mean(gray, mask=mask)[0]
            occupied = mean < self.threshold
            results.append({
                'slot_id': slot['slot_id'],
                'facility_id': self.grid['facility_id'],
                'status': 'occupied' if occupied else 'free',
                'confidence': float(abs(mean - self.threshold) / 255.0)
            })
        return results

if __name__ == '__main__':
    import sys
    img_path = sys.argv[1]
    grid = json.load(open('configs/grid.json'))
    img = cv2.imread(img_path)
    det = SpotDetector(grid)
    out = det.detect(img)
    print(out)
