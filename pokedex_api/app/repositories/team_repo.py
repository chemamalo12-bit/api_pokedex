from sqlmodel import Session, select
from pokedex_api.app.models.team import TeamPokemon


def add_pokemon_to_team(session: Session, team_id: int, pokemon_id: int):
    entry = TeamPokemon(team_id=team_id, pokemon_id=pokemon_id)
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry


def remove_pokemon_from_team(session: Session, team_id: int, pokemon_id: int):
    stmt = select(TeamPokemon).where(
        TeamPokemon.team_id == team_id,
        TeamPokemon.pokemon_id == pokemon_id
    )
    entry = session.exec(stmt).first()
    if entry:
        session.delete(entry)
        session.commit()


def list_team_pokemons(session: Session, team_id: int):
    stmt = select(TeamPokemon).where(TeamPokemon.team_id == team_id)
    return session.exec(stmt).all()
