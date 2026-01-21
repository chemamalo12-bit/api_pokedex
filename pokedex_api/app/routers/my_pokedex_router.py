from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from pokedex_api.app.db.database import get_session
from pokedex_api.app.models.my_pokedex import MyPokedex
from pokedex_api.app.auth.dependencies import get_current_user
from pokedex_api.app.models.user import User

router = APIRouter(prefix="/mypokedex", tags=["My Pokedex"])

@router.post("/capture/{pokemon_id}")
def capturar_pokemon(
    pokemon_id: int,
    session: Session = Depends(get_session),
    user: User = Depends(get_current_user)
):
    entry = MyPokedex(user_id=user.id, pokemon_id=pokemon_id)
    session.add(entry)
    session.commit()
    return {"mensaje": "Pokémon capturado"}

@router.get("/")
def mis_pokemons(
    session: Session = Depends(get_session),
    user: User = Depends(get_current_user)
):
    return session.exec(
        select(MyPokedex).where(MyPokedex.user_id == user.id)
    ).all()
