from typing import Optional
from sqlmodel import SQLModel, Field

class Pokemon(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    tipo: str | None = None
    nivel: int = 1
