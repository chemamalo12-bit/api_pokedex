from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from pokedex_api.app.db.database import get_session
from pokedex_api.app.auth.dependencies import get_current_user

from pokedex_api.app.models.team import Team

router = APIRouter(prefix="/teams", tags=["Teams"])


@router.post("/")
def create_team(
    name: str,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    team = Team(name=name, user_id=user.id)
    session.add(team)
    session.commit()
    session.refresh(team)
    return team


@router.get("/")
def list_teams(
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    stmt = select(Team).where(Team.user_id == user.id)
    return session.exec(stmt).all()


@router.put("/{team_id}")
def rename_team(
    team_id: int,
    name: str,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    team = session.get(Team, team_id)
    if not team or team.user_id != user.id:
        raise HTTPException(status_code=404, detail="No encontrado")

    team.name = name
    session.commit()
    session.refresh(team)
    return team
from fastapi import Depends
from sqlmodel import Session

from pokedex_api.app.db.database import get_session
from pokedex_api.app.repositories.team_repo import (
    add_pokemon_to_team,
    remove_pokemon_from_team,
    list_team_pokemons
)


@router.post("/{team_id}/pokemon/{pokemon_id}")
def add_pokemon_to_team_endpoint(
    team_id: int,
    pokemon_id: int,
    session: Session = Depends(get_session),
):
    return add_pokemon_to_team(session, team_id, pokemon_id)


@router.delete("/{team_id}/pokemon/{pokemon_id}")
def remove_pokemon_from_team_endpoint(
    team_id: int,
    pokemon_id: int,
    session: Session = Depends(get_session),
):
    remove_pokemon_from_team(session, team_id, pokemon_id)
    return {"detail": "Pokemon eliminado del team"}


@router.get("/{team_id}/pokemon")
def list_team_pokemons_endpoint(
    team_id: int,
    session: Session = Depends(get_session),
):
    return list_team_pokemons(session, team_id)
