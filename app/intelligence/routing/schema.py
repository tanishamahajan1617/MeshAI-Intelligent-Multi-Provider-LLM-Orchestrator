from pydantic import BaseModel

from app.intelligence.candidate.schema import CandidateList
from app.intelligence.intent.schema import IntentAnalysis
from app.intelligence.ranking.schema import RankingDecision


class RoutingResult(BaseModel):
    intent: IntentAnalysis
    candidates: CandidateList
    decision: RankingDecision