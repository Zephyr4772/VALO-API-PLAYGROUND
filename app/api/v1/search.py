"""
Search API Endpoint
===================
Search for players, teams, and events.
"""
from fastapi import APIRouter, Query
from ...services.vlr_service import vlr_service

router = APIRouter(prefix="/search", tags=["Search"])


@router.get(
    "",
    summary="Search",
    description="Search for players, teams, or events."
)
def search(
    q: str = Query(..., min_length=2, description="Search query (min 2 characters)"),
    type: str = Query(
        default="all",
        description="Filter by type: all, players, teams, events"
    ),
    limit: int = Query(default=10, ge=1, le=50)
):
    """
    Search across Valorant esports data.
    
    - **q**: Search query (player names, team names, event names)
    - **type**: Filter results by type
    - **limit**: Maximum results to return
    """
    results = vlr_service.search(query=q, search_type=type, limit=limit)
    return {
        "query": q,
        "type": type,
        "results": results,
        "count": len(results)
    }
