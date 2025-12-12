
from fastapi import APIRouter
from ..models import AssistantQuery, AssistantAnswer
from ...ai.assistant import answer

router = APIRouter()

@router.post('/assistant/query', response_model=AssistantAnswer)
async def assistant(q: AssistantQuery):
    ans = answer(q.query, q.context)
    return AssistantAnswer(answer=ans)
