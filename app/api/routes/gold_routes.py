from fastapi import APIRouter, Query
from app.schemas.gold_schemas import GoldPriceResponse, GoldStatisticsResponse
from app.services.gold_service import GoldService

router = APIRouter(prefix="/gold", tags=["Gold Market Data"])
gold_service = GoldService()


@router.get("/price", response_model=GoldPriceResponse, summary="Get current gold price")
async def get_gold_price(
    currency: str = Query(default="USD", min_length=3, max_length=3, description="3-letter currency code (e.g. USD, EUR, GBP, LKR)")
) -> GoldPriceResponse:
    return await gold_service.get_current_gold_price(currency=currency)


@router.get("/statistics", response_model=GoldStatisticsResponse, summary="Get gold market statistics")
async def get_gold_statistics(
    currency: str = Query(default="USD", min_length=3, max_length=3, description="3-letter currency code (e.g. USD, EUR, GBP, LKR)")
) -> GoldStatisticsResponse:
    return await gold_service.get_statistics(currency=currency)
