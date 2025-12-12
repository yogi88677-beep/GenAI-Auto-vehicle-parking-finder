
from typing import Dict

POLICIES = {
    'pricing': 'Dynamic pricing applies during events. Accessible and EV spots are exempt from surcharges.',
    'rules': 'Parking rules: No idling > 10 min, reserved spots honored for 15 min grace, ANPR enforced.'
}

def answer(query: str, context: Dict = None) -> str:
    q = query.lower()
    if 'price' in q or 'pricing' in q:
        return POLICIES['pricing']
    if 'rule' in q or 'policy' in q:
        return POLICIES['rules']
    return 'Nearest available parking is shown in the app. For specific policies, ask about pricing or rules.'
