from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.gold_routes import router as gold_router
from app.api.routes.analysis_routes import router as analysis_router

app = FastAPI(
    title="GoldMarketAnalyst-AI API",
    description="Real-time Gold Market Data & AI-Powered Structured Market Analysis API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(gold_router, prefix="/api/v1")
app.include_router(analysis_router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "service": "GoldMarketAnalyst-AI"}
