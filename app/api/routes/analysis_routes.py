from fastapi import APIRouter, Query
from app.schemas.analysis import GoldAnalysisResponse
from app.services.analysis_service import AnalysisService

router = APIRouter(prefix="/analysis", tags=["AI Gold Analysis"])
analysis_service = AnalysisService()


@router.get("/gold", response_model=GoldAnalysisResponse, summary="Get AI-powered gold market analysis")
async def analyze_gold_market(
    currency: str = Query(default="USD", min_length=3, max_length=3, description="3-letter currency code (e.g. USD, EUR, GBP, LKR)")
) -> GoldAnalysisResponse:
    return await analysis_service.analyze_gold(currency=currency)
