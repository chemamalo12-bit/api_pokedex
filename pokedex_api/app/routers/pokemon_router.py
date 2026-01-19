from fastapi import APIRouter, HTTPException
from pokedex_api.app.services.pokeapi_service import ServicioPokeAPI, ErrorPokeAPI

router = APIRouter(prefix="/pokemon", tags=["Pokemon"])

servicio = ServicioPokeAPI()


@router.get("/{id_o_nombre}")
async def obtener_pokemon(id_o_nombre: str):
    try:
        data = await servicio.get_pokemon(id_o_nombre)
        return {
            "id": data["id"],
            "nombre": data["name"],
            "altura": data["height"],
            "peso": data["weight"]
        }
    except ErrorPokeAPI as e:
        raise HTTPException(status_code=404, detail=str(e))
