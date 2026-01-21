from pydantic import BaseModel

class PokedexStatsResponse(BaseModel):
    total_entries: int
    total_captured: int
    total_favorites: int
    completion_percentage: float
