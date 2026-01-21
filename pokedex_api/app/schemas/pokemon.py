from pydantic import BaseModel
from typing import List, Optional


class PokemonCardResponse(BaseModel):
    id: int
    name: str
    types: List[str]
    image: Optional[str] = None
    height: int
    weight: int
