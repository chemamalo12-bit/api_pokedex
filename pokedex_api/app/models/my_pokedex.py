from sqlmodel import SQLModel, Field
from typing import Optional

class MyPokedex(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    pokemon_id: int
