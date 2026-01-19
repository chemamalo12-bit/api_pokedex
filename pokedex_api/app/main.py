from fastapi import FastAPI
from pokedex_api.app.routers.pokemon_router import router as pokemon_router

app = FastAPI(
    title="API Pokédex",
    description="API REST para la gestión de una Pokédex personal",
    version="1.0.0"
)
app.include_router(pokemon_router)


@app.get("/")
def raiz():

    return {"mensaje": "La API Pokédex está funcionando correctamente"}

from pokedex_api.app.services.pokeapi_service import ServicioPokeAPI, ErrorPokeAPI


@app.get("/prueba/pokemon/{id_o_nombre}")
async def prueba_pokemon(id_o_nombre: str):
    servicio = ServicioPokeAPI()
    try:
        data = await servicio.get_pokemon(id_o_nombre)
        return {"nombre": data.get("name"), "id": data.get("id")}
    except ErrorPokeAPI as e:
        return {"error": str(e)}
from pokedex_api.app.models import Pokemon
from pokedex_api.app.services.pokemon_service import PokemonService

pokemon_service = PokemonService()

@app.get("/pokemons")
def listar_pokemons():
    return pokemon_service.get_all()

@app.get("/pokemons/{pokemon_id}")
def obtener_pokemon(pokemon_id: int):
    pokemon = pokemon_service.get_by_id(pokemon_id)
    if not pokemon:
        return {"error": "Pokémon no encontrado"}
    return pokemon

@app.post("/pokemons")
def crear_pokemon(pokemon: Pokemon):
    return pokemon_service.create(pokemon)

@app.delete("/pokemons/{pokemon_id}")
def borrar_pokemon(pokemon_id: int):
    ok = pokemon_service.delete(pokemon_id)
    if not ok:
        return {"error": "Pokémon no encontrado"}
    return {"mensaje": "Pokémon eliminado"}

