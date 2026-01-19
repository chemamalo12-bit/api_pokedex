from pydantic import BaseModel

class Pokemon(BaseModel):
    id: int
    nombre: str
    tipo: str
    nivel: int
