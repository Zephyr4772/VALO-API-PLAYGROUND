"""
News API Endpoints
==================
Latest Valorant esports news.
"""
from fastapi import APIRouter
from ...services.vlr_service import vlr_service
from ...schemas.responses import NewsResponse

router = APIRouter(prefix="/news", tags=["News"])


@router.get(
    "",
    response_model=NewsResponse,
    summary="Get latest news",
    description="Returns the latest Valorant esports news articles."
)
def get_news():
    """
    Get latest Valorant esports news from VLR.gg.
    """
    articles = vlr_service.get_news()
    return NewsResponse(articles=articles, count=len(articles))
