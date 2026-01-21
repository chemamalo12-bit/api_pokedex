from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
import csv
from fastapi.responses import StreamingResponse
from io import StringIO
from pokedex_api.app.schemas.stats import PokedexStatsResponse

from pokedex_api.app.models.my_pokedex import MyPokedex
from sqlmodel import select

from pokedex_api.app.db.database import get_session
from pokedex_api.app.auth.dependencies import get_current_user

from pokedex_api.app.models.pokedex import PokedexEntry
from pokedex_api.app.services.pokeapi_service import ServicioPokeAPI, ErrorPokeAPI

router = APIRouter(prefix="/pokedex", tags=["Pokedex"])

@router.get("/")
def listar_pokedex(
    session: Session = Depends(get_session),
):
    return session.exec(select(PokedexEntry)).all()

@router.post("/")
async def add_pokemon(
    pokemon_name: str,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    service = ServicioPokeAPI()

    try:
        pokemon = await service.get_pokemon(pokemon_name)
    except ErrorPokeAPI:
        raise HTTPException(status_code=404, detail="Pokémon no existe")

    entry = PokedexEntry(
        pokemon_name=pokemon["name"],
        pokemon_id=pokemon["id"],
        user_id=user.id,
        captured=True,
    )

    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry

@router.patch("/{entry_id}")
def update_entry(
    entry_id: int,
    captured: bool,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    entry = session.get(PokedexEntry, entry_id)
    if not entry or entry.user_id != user.id:
        raise HTTPException(status_code=404, detail="No encontrado")

    entry.captured = captured
    session.commit()
    session.refresh(entry)
    return entry


@router.delete("/{entry_id}")
def delete_entry(
    entry_id: int,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    entry = session.get(PokedexEntry, entry_id)
    if not entry or entry.user_id != user.id:
        raise HTTPException(status_code=404, detail="No encontrado")

    session.delete(entry)
    session.commit()
    return {"ok": True}

@router.get("/pokedex/stats", response_model=PokedexStatsResponse)
def pokedex_stats(
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user)
):
    entries = session.exec(
        select(MyPokedex).where(MyPokedex.user_id == current_user.id)
    ).all()

    total_entries = len(entries)
    total_captured = len([e for e in entries if e.captured])
    total_favorites = len([e for e in entries if e.favorite])

    completion_percentage = (
        (total_captured / total_entries) * 100 if total_entries > 0 else 0
    )

    return PokedexStatsResponse(
        total_entries=total_entries,
        total_captured=total_captured,
        total_favorites=total_favorites,
        completion_percentage=round(completion_percentage, 2)
    )

@router.get("/pokedex/export")
def export_pokedex(
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user)
):
    entries = session.exec(
        select(MyPokedex).where(MyPokedex.user_id == current_user.id)
    ).all()

    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "pokemon_id", "captured", "favorite"])

    for e in entries:
        writer.writerow([e.id, e.pokemon_id, e.captured, e.favorite])

    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=pokedex.csv"}
    )
