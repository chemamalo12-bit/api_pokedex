from fastapi import APIRouter, Depends, Query, HTTPException
from pokedex_api.app.auth.dependencies import get_current_user

from pokedex_api.app.services.pokeapi_service import ServicioPokeAPI, ErrorPokeAPI

router = APIRouter(prefix="/pokemon", tags=["Pokemon"])

@router.get("/search")
async def search_pokemon(
    limit: int = Query(20, le=100),
    offset: int = 0,
    user=Depends(get_current_user),
):
    service = ServicioPokeAPI()
    return await service.search_pokemon(limit=limit, offset=offset)



@router.get("/{id_or_name}")
async def get_pokemon(
    id_or_name: str,
    user=Depends(get_current_user),
):
    service = ServicioPokeAPI()
    try:
        return await service.get_pokemon(id_or_name)
    except ErrorPokeAPI as e:
        raise HTTPException(status_code=404, detail=str(e))



@router.get("/{id_or_name}/card")
async def get_pokemon_card(
    id_or_name: str,
    user=Depends(get_current_user),
):
    service = ServicioPokeAPI()
    try:
        return await service.get_pokemon_card(id_or_name)
    except ErrorPokeAPI as e:
        raise HTTPException(status_code=404, detail=str(e))
